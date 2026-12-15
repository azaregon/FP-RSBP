"""SWI-Prolog Subprocess JSON Bridge & FOL Inference Engine (Layer 2).

Executes `rules.pl` via isolated `swipl` subprocess with JSON I/O when SWI-Prolog
is installed on the host/container (guaranteed inside Docker). When `swipl` is not
installed on a developer workstation, transparently falls back to an exact
Horn-clause Python evaluator of the same 6 predicates and reports the active
backend honestly in `PrologInferenceResult.backend`.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

from app.models.schemas import GRADE_RANK, Grade, TranscriptEntry
from app.reasoning.prereq_cnf import CourseCNF
from app.repositories.catalog import CatalogRepository

RULES_PL_PATH = Path(__file__).resolve().parent / "rules.pl"


def find_swipl_binary() -> str | None:
    """Locate `swipl` executable on PATH or standard Windows install locations."""
    found = shutil.which("swipl")
    if found:
        return found
    for candidate in (
        r"C:\Program Files\swipl\bin\swipl.exe",
        r"C:\Program Files (x86)\swipl\bin\swipl.exe",
    ):
        if Path(candidate).exists():
            return candidate
    return None


@dataclass
class PrologInferenceResult:
    backend: str  # "swi-prolog" or "python-fol-fallback"
    has_skill: dict[str, tuple[str, Grade]] = field(default_factory=dict)
    weak_skill: dict[str, tuple[str, Grade]] = field(default_factory=dict)
    eligible_courses: set[str] = field(default_factory=set)
    skill_gaps: list[str] = field(default_factory=list)
    recommendations: list[tuple[str, str]] = field(default_factory=list)  # (course_code, skill_id)
    blocked_pairs: list[tuple[str, str]] = field(default_factory=list)  # (failed_code, blocked_code)
    passed_courses: dict[str, Grade] = field(default_factory=dict)
    in_progress_courses: set[str] = field(default_factory=set)
    mastered_courses: dict[str, Grade] = field(default_factory=dict)
    weak_courses: dict[str, Grade] = field(default_factory=dict)
    failed_courses: set[str] = field(default_factory=set)
    derivations: list[str] = field(default_factory=list)


def _pl_atom(val: str) -> str:
    escaped = val.replace("\\", "\\\\").replace("'", "\\'")
    return f"'{escaped}'"


class PrologInferenceEngine:
    """Runs SWI-Prolog rules.pl (or exact FOL fallback) over student transcripts."""

    def __init__(self, catalog: CatalogRepository, cnf_map: dict[str, CourseCNF]) -> None:
        self.catalog = catalog
        self.cnf_map = cnf_map
        self.swipl_bin = find_swipl_binary()

    @property
    def has_native_swipl(self) -> bool:
        return self.swipl_bin is not None

    def _classify_transcript(
        self,
        transcript: list[TranscriptEntry],
        pass_threshold: Grade,
        skill_threshold: Grade,
        retake_weak_courses: list[str] | None = None,
    ) -> tuple[dict[str, Grade], set[str], dict[str, Grade], dict[str, Grade], set[str]]:
        best_grade: dict[str, tuple[int, Grade, str | None]] = {}
        in_progress: set[str] = set()
        for entry in transcript:
            if entry.course_code not in self.catalog.courses:
                continue
            if entry.status == "IN_PROGRESS":
                in_progress.add(entry.course_code)
                continue
            rank = GRADE_RANK[entry.grade]
            prev = best_grade.get(entry.course_code)
            if prev is None or rank > prev[0]:
                best_grade[entry.course_code] = (rank, entry.grade, entry.status)

        pass_min = GRADE_RANK[pass_threshold]
        skill_min = GRADE_RANK[skill_threshold]
        forced_retakes = set(retake_weak_courses or [])

        passed_all: dict[str, Grade] = {}
        mastered: dict[str, Grade] = {}
        weak: dict[str, Grade] = {}
        failed: set[str] = set()

        for code, (rank, grade, status) in sorted(best_grade.items()):
            in_progress.discard(code)
            if status == "FAILED" or rank < pass_min:
                failed.add(code)
            else:
                passed_all[code] = grade
                if rank >= skill_min:
                    mastered[code] = grade
                else:
                    weak[code] = grade

        # In-progress courses count as expected-to-pass for next-semester prerequisite unlocking
        for code in sorted(in_progress):
            passed_all[code] = pass_threshold

        for code in forced_retakes:
            if code in weak:
                passed_all.pop(code, None)

        return passed_all, in_progress, mastered, weak, failed

    def infer(
        self,
        transcript: list[TranscriptEntry],
        profession_id: str | None = None,
        pass_threshold: Grade = "C",
        skill_threshold: Grade = "B",
        retake_weak_courses: list[str] | None = None,
    ) -> PrologInferenceResult:
        passed_all, in_progress, mastered_courses, weak_courses, failed_courses = self._classify_transcript(
            transcript=transcript,
            pass_threshold=pass_threshold,
            skill_threshold=skill_threshold,
            retake_weak_courses=retake_weak_courses,
        )

        if self.swipl_bin and RULES_PL_PATH.exists():
            try:
                res = self._run_swipl(
                    passed_all=passed_all,
                    mastered_courses=mastered_courses,
                    weak_courses=weak_courses,
                    failed_courses=failed_courses,
                    profession_id=profession_id,
                    pass_threshold=pass_threshold,
                    skill_threshold=skill_threshold,
                )
                res.in_progress_courses = in_progress
                return res
            except Exception:
                # Fall back safely to exact Python FOL evaluator
                pass

        res = self._run_python_fol(
            passed_all=passed_all,
            mastered_courses=mastered_courses,
            weak_courses=weak_courses,
            failed_courses=failed_courses,
            profession_id=profession_id,
            pass_threshold=pass_threshold,
            skill_threshold=skill_threshold,
        )
        res.in_progress_courses = in_progress
        return res

    def _run_swipl(
        self,
        passed_all: dict[str, Grade],
        mastered_courses: dict[str, Grade],
        weak_courses: dict[str, Grade],
        failed_courses: set[str],
        profession_id: str | None,
        pass_threshold: Grade,
        skill_threshold: Grade,
    ) -> PrologInferenceResult:
        facts: list[str] = []
        for code in sorted(self.catalog.courses):
            facts.append(f"course({_pl_atom(code)}).")

        for nxt, parents in sorted(self.catalog.prereq_parents.items()):
            for pre in parents:
                facts.append(f"prereq({_pl_atom(pre)}, {_pl_atom(nxt)}).")

        for code, cnf in sorted(self.cnf_map.items()):
            for idx, clause in enumerate(cnf.clauses):
                atoms = ", ".join(_pl_atom(p) for p in clause)
                facts.append(f"cnf_clause({_pl_atom(code)}, {idx}, [{atoms}]).")

        for edge in self.catalog.teaches:
            facts.append(
                f"teaches({_pl_atom(edge.course_code)}, {_pl_atom(edge.skill_id)}, {_pl_atom(edge.level)})."
            )

        for req in self.catalog.required_for:
            facts.append(
                f"required_for({_pl_atom(req.skill_id)}, {_pl_atom(req.profession_id)}, {req.combined_weight})."
            )

        student = "student"
        for code, grade in sorted(passed_all.items()):
            facts.append(f"passed({_pl_atom(student)}, {_pl_atom(code)}, {_pl_atom(grade)}).")
        for code in sorted(failed_courses):
            facts.append(f"failed({_pl_atom(student)}, {_pl_atom(code)}).")

        fd, tmp_path = tempfile.mkstemp(suffix=".pl", prefix="spp_facts_")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write("\n".join(facts) + "\n")

            prof_term = _pl_atom(profession_id) if profession_id else "none"
            goal = (
                f"run_inference_json({_pl_atom(student)}, {prof_term}, "
                f"{_pl_atom(pass_threshold)}, {_pl_atom(skill_threshold)})"
            )
            cmd = [
                str(self.swipl_bin),
                "-q",
                "-s",
                str(RULES_PL_PATH),
                "-s",
                tmp_path,
                "-g",
                goal,
                "-t",
                "halt",
            ]
            proc = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=10,
                check=True,
            )
            payload = json.loads(proc.stdout.strip())
        finally:
            try:
                os.remove(tmp_path)
            except OSError:
                pass

        has_skill: dict[str, tuple[str, Grade]] = {}
        for row in payload.get("mastered", []):
            sid, code, grade = row["skill"], row["course"], row["grade"]
            prev = has_skill.get(sid)
            if prev is None or GRADE_RANK[grade] > GRADE_RANK[prev[1]]:
                has_skill[sid] = (code, grade)

        weak_skill: dict[str, tuple[str, Grade]] = {}
        for row in payload.get("weak", []):
            sid, code, grade = row["skill"], row["course"], row["grade"]
            if sid not in has_skill:
                prev = weak_skill.get(sid)
                if prev is None or GRADE_RANK[grade] > GRADE_RANK[prev[1]]:
                    weak_skill[sid] = (code, grade)

        blocked_pairs = [(r["failed"], r["blocked"]) for r in payload.get("blocked", [])]
        recs = [(r["course"], r["skill"]) for r in payload.get("recommendations", [])]

        derivations = self._format_derivations(
            has_skill=has_skill,
            weak_skill=weak_skill,
            blocked_pairs=blocked_pairs,
            pass_threshold=pass_threshold,
            skill_threshold=skill_threshold,
        )

        return PrologInferenceResult(
            backend="swi-prolog",
            has_skill=has_skill,
            weak_skill=weak_skill,
            eligible_courses=set(payload.get("eligible", [])),
            skill_gaps=list(payload.get("gaps", [])),
            recommendations=recs,
            blocked_pairs=blocked_pairs,
            passed_courses=passed_all,
            mastered_courses=mastered_courses,
            weak_courses=weak_courses,
            failed_courses=failed_courses,
            derivations=derivations,
        )

    def _run_python_fol(
        self,
        passed_all: dict[str, Grade],
        mastered_courses: dict[str, Grade],
        weak_courses: dict[str, Grade],
        failed_courses: set[str],
        profession_id: str | None,
        pass_threshold: Grade,
        skill_threshold: Grade,
    ) -> PrologInferenceResult:
        # 1. has_skill(S, K, SkillMin)
        has_skill: dict[str, tuple[str, Grade]] = {}
        for code, grade in sorted(mastered_courses.items()):
            for edge in self.catalog.teaches_by_course.get(code, []):
                prev = has_skill.get(edge.skill_id)
                if prev is None or GRADE_RANK[grade] > GRADE_RANK[prev[1]]:
                    has_skill[edge.skill_id] = (code, grade)

        # 2. weak_skill(S, K, C, G, PassMin, SkillMin)
        weak_skill: dict[str, tuple[str, Grade]] = {}
        for code, grade in sorted(weak_courses.items()):
            for edge in self.catalog.teaches_by_course.get(code, []):
                if edge.skill_id not in has_skill:
                    prev = weak_skill.get(edge.skill_id)
                    if prev is None or GRADE_RANK[grade] > GRADE_RANK[prev[1]]:
                        weak_skill[edge.skill_id] = (code, grade)

        # 3. eligible(S, C, PassMin) over SymPy CNF clauses
        eligible_courses: set[str] = set()
        for code in self.catalog.courses:
            if code in passed_all:
                continue
            cnf = self.cnf_map.get(code)
            clauses = cnf.clauses if cnf else []
            if all(any(p in passed_all for p in or_clause) for or_clause in clauses):
                eligible_courses.add(code)

        # 4 & 5. gap(S, J, K) & recommend(S, J, C, K)
        gaps: list[str] = []
        recs: list[tuple[str, str]] = []
        if profession_id:
            for req in sorted(
                self.catalog.required_by_profession.get(profession_id, []),
                key=lambda r: (-r.combined_weight, r.skill_id),
            ):
                if req.skill_id not in has_skill:
                    gaps.append(req.skill_id)
                    for t_edge in self.catalog.teaches_by_skill.get(req.skill_id, []):
                        if t_edge.course_code not in passed_all:
                            recs.append((t_edge.course_code, req.skill_id))

        # 6. blocked(S, F, C) via prereq_plus
        blocked_pairs: list[tuple[str, str]] = []
        for f_code in sorted(failed_courses):
            for downstream in sorted(self.catalog.downstream_map.get(f_code, set())):
                blocked_pairs.append((f_code, downstream))

        derivations = self._format_derivations(
            has_skill=has_skill,
            weak_skill=weak_skill,
            blocked_pairs=blocked_pairs,
            pass_threshold=pass_threshold,
            skill_threshold=skill_threshold,
        )

        return PrologInferenceResult(
            backend="python-fol-fallback",
            has_skill=has_skill,
            weak_skill=weak_skill,
            eligible_courses=eligible_courses,
            skill_gaps=gaps,
            recommendations=sorted(set(recs)),
            blocked_pairs=blocked_pairs,
            passed_courses=passed_all,
            mastered_courses=mastered_courses,
            weak_courses=weak_courses,
            failed_courses=failed_courses,
            derivations=derivations,
        )

    @staticmethod
    def _format_derivations(
        has_skill: dict[str, tuple[str, Grade]],
        weak_skill: dict[str, tuple[str, Grade]],
        blocked_pairs: list[tuple[str, str]],
        pass_threshold: Grade,
        skill_threshold: Grade,
    ) -> list[str]:
        out: list[str] = []
        for sid, (code, grade) in sorted(has_skill.items())[:10]:
            out.append(
                f"has_skill(student, '{sid}', '{skill_threshold}') :- "
                f"passed(student, '{code}', '{grade}'), teaches('{code}', '{sid}', _)."
            )
        for sid, (code, grade) in sorted(weak_skill.items())[:6]:
            out.append(
                f"weak_skill(student, '{sid}', '{code}', '{grade}') :- "
                f"pass_ok('{grade}', '{pass_threshold}'), \\+ grade_ok('{grade}', '{skill_threshold}')."
            )
        for f_code, b_code in blocked_pairs[:8]:
            out.append(
                f"blocked(student, '{f_code}', '{b_code}') :- "
                f"failed(student, '{f_code}'), prereq_plus('{f_code}', '{b_code}')."
            )
        return out

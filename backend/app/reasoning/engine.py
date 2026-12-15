"""Unified Layer 2 HybridReasoningEngine implementing `ReasoningProvider`.

Orchestrates:
- Neo4j Cypher Q1-Q6 & GDS (`Neo4jReasoningClient`)
- SymPy Boolean CNF Prerequisite Normalizer (`prereq_cnf.py`)
- SWI-Prolog FOL Inference Rules (`PrologInferenceEngine` + `rules.pl`)
- Z3 MaxSMT Semester Packer + Genuine Unsat Core (`schedule_z3`)
- Deterministic Greedy Topological Fallback (`schedule_greedy`)
"""

from __future__ import annotations

import time

from collections import defaultdict

from app.models.schemas import (
    RELIGION_COURSE_BY_KEY,
    RELIGION_COURSES,
    SKILL_LEVEL_WEIGHT,
    BlockedCourseInfo,
    CareerPivotCost,
    CourseExplanation,
    CourseGraphResponse,
    CourseSemesterDiff,
    Grade,
    GraphEdge,
    GraphNode,
    MultiTrackAdvisory,
    PairwiseCourseDiff,
    PlanGenerateRequest,
    PlanGenerateResponse,
    PlannedSemester,
    PrereqChainStep,
    ProfessionReadinessCard,
    ProfessionSummary,
    ReadinessCompareRequest,
    ReadinessCompareResponse,
    ReasoningTrace,
    RemediationHint,
    SkillPathEvidence,
    SkillStatusItem,
    SkillSummary,
    TopicCourseDetail,
    TopicExploreResponse,
    TopicNode,
    TopicSkillDetail,
    TopicSummary,
    TranscriptEntry,
    UnavailableOffering,
    UnsatDiagnostics,
    WhatIfRequest,
    WhatIfResponse,
)
from app.reasoning.neo4j_client import (
    Q1_PROFESSION_CLOSURE,
    Q5_WHAT_IF_CHAINS,
    Neo4jReasoningClient,
)
from app.reasoning.planner_greedy import PlanningConstraints, schedule_greedy
from app.reasoning.planner_z3 import schedule_z3
from app.reasoning.prereq_cnf import build_catalog_cnf_map
from app.reasoning.prolog_engine import PrologInferenceEngine
from app.repositories.catalog import CatalogRepository


class HybridReasoningEngine:
    """Layer 2 production reasoning engine plugged into `LiveReasoningProvider`."""

    mode: str = "live"

    def __init__(self, catalog: CatalogRepository) -> None:
        self.catalog = catalog
        self.cnf_map = build_catalog_cnf_map(catalog)
        self.prolog = PrologInferenceEngine(catalog, self.cnf_map)
        self.neo4j = Neo4jReasoningClient(catalog)

    # -----------------------------------------------------------------------
    # Skill Summary & Elective Utility Helpers
    # -----------------------------------------------------------------------

    def _compute_elective_utilities(
        self,
        profession_id: str | None,
        topic_id: str | None,
        has_skill: dict[str, tuple[str, Grade]],
        passed_all: dict[str, Grade],
        secondary_profession_id: str | None = None,
    ) -> dict[str, tuple[float, list[str]]]:
        utilities: dict[str, tuple[float, list[str]]] = {}

        def _score_for_prof(pid: str) -> dict[str, tuple[float, list[str]]]:
            out: dict[str, tuple[float, list[str]]] = {}
            req_map = {
                e.skill_id: e
                for e in self.catalog.required_by_profession.get(pid, [])
            }
            for code, course in sorted(self.catalog.courses.items()):
                if course.category != "elective" or code in passed_all:
                    continue
                score = 0.0
                closed: list[str] = []
                for t_edge in self.catalog.teaches_by_course.get(code, []):
                    req = req_map.get(t_edge.skill_id)
                    if not req:
                        continue
                    lvl_w = SKILL_LEVEL_WEIGHT.get(t_edge.level, 0.75)
                    if t_edge.skill_id not in has_skill:
                        score += req.combined_weight * lvl_w
                        closed.append(t_edge.skill_id)
                    else:
                        score += round(0.25 * req.combined_weight * lvl_w, 4)
                        closed.append(t_edge.skill_id)
                if score > 0:
                    out[code] = (round(score, 4), sorted(set(closed)))
            return out

        if profession_id:
            primary_scores = _score_for_prof(profession_id)
            if secondary_profession_id and secondary_profession_id != profession_id:
                secondary_scores = _score_for_prof(secondary_profession_id)
                all_codes = sorted(set(primary_scores) | set(secondary_scores))
                for code in all_codes:
                    p_val, p_sk = primary_scores.get(code, (0.0, []))
                    s_val, s_sk = secondary_scores.get(code, (0.0, []))
                    blended = round(0.7 * p_val + 0.3 * s_val, 4)
                    if blended > 0:
                        utilities[code] = (blended, sorted(set(p_sk) | set(s_sk)))
            else:
                utilities = primary_scores
        elif topic_id:
            subtopics = set(self.catalog.get_subtopic_ids(topic_id))
            for code, course in sorted(self.catalog.courses.items()):
                if course.category != "elective" or code in passed_all:
                    continue
                in_topic = any(t in subtopics for t in course.topics)
                matching_skills = [
                    e.skill_id
                    for e in self.catalog.teaches_by_course.get(code, [])
                    if self.catalog.skills[e.skill_id].topic_id in subtopics
                ]
                if in_topic or matching_skills:
                    score = (1.0 if in_topic else 0.0) + 0.5 * len(matching_skills)
                    utilities[code] = (round(score, 4), sorted(set(matching_skills)))

        return utilities

    def _build_multi_track_advisory(
        self,
        has_skill: dict[str, tuple[str, Grade]],
        weak_skill: dict[str, tuple[str, Grade]],
        passed_all: dict[str, Grade],
        primary_prof_id: str | None,
    ) -> MultiTrackAdvisory:
        """Detect when a student already took electives/skills spanning >= 2 professions."""
        pivot_costs: list[CareerPivotCost] = []
        active_profs: list[str] = []
        taken_electives = {
            c
            for c in passed_all
            if c in self.catalog.courses and self.catalog.courses[c].category == "elective"
        }
        cross_track_electives: set[str] = set()
        profs_with_taken_electives: set[str] = set()

        for prof in sorted(self.catalog.professions.values(), key=lambda p: p.id):
            req_skills = {e.skill_id for e in self.catalog.required_by_profession.get(prof.id, [])}
            summary = self._build_skill_summary(
                profession_id=prof.id,
                topic_id=None,
                has_skill=has_skill,
                weak_skill=weak_skill,
                passed_all=passed_all,
                planned_codes=set(),
            )
            matching_taken = sorted(
                c
                for c in taken_electives
                if any(t.skill_id in req_skills for t in self.catalog.teaches_by_course.get(c, []))
            )
            if matching_taken:
                profs_with_taken_electives.add(prof.id)
                if primary_prof_id and prof.id != primary_prof_id:
                    cross_track_electives.update(matching_taken)

            utils = self._compute_elective_utilities(prof.id, None, has_skill, passed_all)
            rem_elec_sks = sum(self.catalog.courses[c].credits for c in utils)
            if summary.readiness_pct >= 25.0 or matching_taken:
                active_profs.append(prof.name)

            pivot_costs.append(
                CareerPivotCost(
                    profession_id=prof.id,
                    profession_name=prof.name,
                    current_readiness_pct=summary.readiness_pct,
                    remaining_elective_sks=rem_elec_sks,
                    matching_electives_taken=matching_taken,
                )
            )

        detected = len(profs_with_taken_electives) >= 2 or len(cross_track_electives) >= 1
        if detected:
            parts = [
                f"{pc.profession_name} ({pc.current_readiness_pct}%, +{pc.remaining_elective_sks} SKS electives)"
                for pc in pivot_costs
            ]
            summary_txt = (
                f"Cross-track electives detected ({', '.join(sorted(cross_track_electives)) or 'multi-profession'}). "
                f"Pivot comparison: {' · '.join(parts)}. Consider enabling Secondary track for a hybrid plan."
            )
        else:
            summary_txt = "Transcript aligns cleanly with a single career track."

        return MultiTrackAdvisory(
            detected=detected,
            active_professions=active_profs,
            cross_track_electives_taken=sorted(cross_track_electives),
            summary=summary_txt,
            pivot_costs=pivot_costs,
        )

    def _build_skill_summary(
        self,
        profession_id: str | None,
        topic_id: str | None,
        has_skill: dict[str, tuple[str, Grade]],
        weak_skill: dict[str, tuple[str, Grade]],
        passed_all: dict[str, Grade],
        planned_codes: set[str],
    ) -> SkillSummary:
        mastered_items: list[SkillStatusItem] = []
        weak_items: list[SkillStatusItem] = []
        missing_items: list[SkillStatusItem] = []

        if profession_id:
            req_edges = sorted(
                self.catalog.required_by_profession.get(profession_id, []),
                key=lambda e: (-e.combined_weight, e.skill_id),
            )
            skill_specs = [(e.skill_id, e.importance, e.combined_weight) for e in req_edges]
        elif topic_id:
            subtopics = set(self.catalog.get_subtopic_ids(topic_id))
            topic_skills = sorted(
                (s for s in self.catalog.skills.values() if s.topic_id in subtopics),
                key=lambda s: s.id,
            )
            skill_specs = [(s.id, "essential", 1.0) for s in topic_skills]
        else:
            skill_specs = [
                (s.id, "essential", 1.0)
                for s in sorted(self.catalog.skills.values(), key=lambda x: x.id)
            ]

        total_weight = sum(w for _, _, w in skill_specs) or 1.0
        covered_weight = 0.0
        projected_weight = 0.0
        essential_total = sum(1 for _, imp, _ in skill_specs if imp == "essential")
        essential_covered = 0

        planned_skills: set[str] = set()
        for code in planned_codes:
            for edge in self.catalog.teaches_by_course.get(code, []):
                planned_skills.add(edge.skill_id)

        for sid, imp, weight in skill_specs:
            skill = self.catalog.skills[sid]
            candidates = sorted(
                {
                    e.course_code
                    for e in self.catalog.teaches_by_skill.get(sid, [])
                    if e.course_code not in passed_all
                }
            )
            if sid in has_skill:
                c_code, grade = has_skill[sid]
                covered_weight += weight
                projected_weight += weight
                if imp == "essential":
                    essential_covered += 1
                mastered_items.append(
                    SkillStatusItem(
                        skill_id=sid,
                        skill_name=skill.name,
                        display_name=skill.display_name,
                        importance=imp,  # type: ignore[arg-type]
                        combined_weight=weight,
                        esco_uri=skill.esco_uri,
                        via_course_code=c_code,
                        via_course_name=self.catalog.courses[c_code].name,
                        grade=grade,
                        candidate_courses=candidates,
                    )
                )
            elif sid in weak_skill:
                c_code, grade = weak_skill[sid]
                projected_weight += weight if sid in planned_skills else weight * 0.5
                weak_items.append(
                    SkillStatusItem(
                        skill_id=sid,
                        skill_name=skill.name,
                        display_name=skill.display_name,
                        importance=imp,  # type: ignore[arg-type]
                        combined_weight=weight,
                        esco_uri=skill.esco_uri,
                        via_course_code=c_code,
                        via_course_name=self.catalog.courses[c_code].name,
                        grade=grade,
                        candidate_courses=candidates or [c_code],
                    )
                )
            else:
                if sid in planned_skills:
                    projected_weight += weight
                missing_items.append(
                    SkillStatusItem(
                        skill_id=sid,
                        skill_name=skill.name,
                        display_name=skill.display_name,
                        importance=imp,  # type: ignore[arg-type]
                        combined_weight=weight,
                        esco_uri=skill.esco_uri,
                        candidate_courses=candidates,
                    )
                )

        readiness_pct = round((covered_weight / total_weight) * 100.0, 1)
        projected_pct = round(min(100.0, (projected_weight / total_weight) * 100.0), 1)
        essential_pct = (
            round((essential_covered / essential_total) * 100.0, 1)
            if essential_total > 0
            else 100.0
        )

        return SkillSummary(
            mastered=mastered_items,
            weak=weak_items,
            missing=missing_items,
            readiness_pct=readiness_pct,
            essential_covered_pct=essential_pct,
            projected_readiness_pct=projected_pct,
        )

    def _build_explanations(
        self,
        scheduled_sem: dict[str, int],
        elective_utilities: dict[str, tuple[float, list[str]]],
        passed_all: dict[str, Grade],
        failed_courses: set[str],
        profession_id: str | None,
    ) -> dict[str, CourseExplanation]:
        explanations: dict[str, CourseExplanation] = {}
        prof = self.catalog.professions.get(profession_id) if profession_id else None
        req_map = (
            {e.skill_id: e for e in self.catalog.required_by_profession.get(profession_id, [])}
            if profession_id
            else {}
        )

        for code in sorted(scheduled_sem.keys()):
            course = self.catalog.courses[code]
            util, _ = elective_utilities.get(code, (0.0, []))
            sources: list[str] = [course.source]

            prereq_steps: list[PrereqChainStep] = []
            ancestors = set(self.catalog.get_transitive_prereqs(code))
            relevant_nodes = ancestors | {code}
            for target_c in sorted(
                relevant_nodes,
                key=lambda x: (self.catalog.courses[x].earliest_semester, x),
            ):
                for pre in self.catalog.prereq_parents.get(target_c, []):
                    if pre not in relevant_nodes:
                        continue
                    if pre in passed_all:
                        st = "passed"
                    elif pre in failed_courses:
                        st = "failed"
                    elif pre in scheduled_sem:
                        st = "planned"
                    else:
                        st = "missing"
                    edge_src = self.catalog.courses[target_c].prereq_sources.get(
                        pre, "ITS Informatics Curriculum 2023"
                    )
                    sources.append(edge_src)
                    prereq_steps.append(
                        PrereqChainStep(
                            from_code=pre,
                            from_name=self.catalog.courses[pre].name,
                            to_code=target_c,
                            to_name=self.catalog.courses[target_c].name,
                            status=st,  # type: ignore[arg-type]
                            source=edge_src,
                        )
                    )

            skill_paths: list[SkillPathEvidence] = []
            for t_edge in self.catalog.teaches_by_course.get(code, []):
                skill = self.catalog.skills[t_edge.skill_id]
                req = req_map.get(t_edge.skill_id)
                sources.append(t_edge.source)
                if req:
                    sources.append(req.source)
                skill_paths.append(
                    SkillPathEvidence(
                        skill_id=skill.id,
                        skill_name=skill.name,
                        display_name=skill.display_name,
                        teach_level=t_edge.level,
                        teach_source=t_edge.source,
                        advisor_reviewed=t_edge.advisor_reviewed,
                        profession_id=prof.id if (prof and req) else None,
                        profession_name=prof.name if (prof and req) else None,
                        importance=req.importance if req else None,
                        combined_weight=req.combined_weight if req else None,
                        job_freq_count=req.job_freq_count if req else None,
                        required_source=req.source if req else None,
                    )
                )

            failed_ancestors = [a for a in ancestors if a in failed_courses]
            delay_clause = ""
            if failed_ancestors:
                fa_parts = []
                for fa in sorted(failed_ancestors):
                    fa_sem = scheduled_sem.get(fa)
                    fa_label = f"{fa} ({self.catalog.courses[fa].name})"
                    if fa_sem is not None:
                        fa_parts.append(f"{fa_label}, retaken in Semester {fa_sem}")
                    else:
                        fa_parts.append(fa_label)
                delay_clause = (
                    f" Waits until Semester {scheduled_sem[code]} because prerequisite "
                    f"{', '.join(fa_parts)} was previously failed."
                )

            if code in failed_courses:
                role = "retake"
                summary = (
                    f"Scheduled for retake in Semester {scheduled_sem[code]} because {course.code} "
                    f"({course.name}) was previously failed and unlocks {course.downstream_count} downstream course(s)."
                )
            elif course.category == "elective" and prof and any(sp.profession_id for sp in skill_paths):
                role = "recommended_elective"
                skill_names = ", ".join(sp.display_name for sp in skill_paths if sp.profession_id)
                summary = (
                    f"Recommended elective for {prof.name} (utility {util:.2f}): teaches {skill_names} "
                    f"with direct ESCO & Indonesian job-posting provenance.{delay_clause}"
                )
            elif course.category == "elective":
                role = "topic_elective"
                summary = (
                    f"Topic-aligned elective scheduled in Semester {scheduled_sem[code]} "
                    f"matching your selected area of interest.{delay_clause}"
                )
            else:
                role = "core"
                if prof and any(sp.profession_id for sp in skill_paths):
                    skill_names = ", ".join(sp.display_name for sp in skill_paths if sp.profession_id)
                    summary = (
                        f"Compulsory core course scheduled in Semester {scheduled_sem[code]}; "
                        f"also builds {skill_names} required for {prof.name}.{delay_clause}"
                    )
                else:
                    summary = (
                        f"Compulsory Informatics core course scheduled in Semester {scheduled_sem[code]} "
                        f"({course.credits} SKS, {course.offered_term} term).{delay_clause}"
                    )

            dedup_sources = list(dict.fromkeys(s for s in sources if s))
            explanations[code] = CourseExplanation(
                course_code=code,
                course_name=course.name,
                summary=summary,
                role=role,  # type: ignore[arg-type]
                utility_score=util,
                prereq_chain=prereq_steps,
                skill_paths=skill_paths,
                sources=dedup_sources,
            )

        return explanations

    def _build_blocked_info(
        self,
        failed_courses: set[str],
        mode_map: dict[str, str] | None = None,
    ) -> list[BlockedCourseInfo]:
        modes = mode_map or {}
        blocked: list[BlockedCourseInfo] = []
        for f_code in sorted(failed_courses):
            if f_code not in self.catalog.courses:
                continue
            f_course = self.catalog.courses[f_code]
            mode = modes.get(f_code, "fail")
            for chain in self.neo4j.get_downstream_chains(f_code):
                target = chain[-1]
                blocked.append(
                    BlockedCourseInfo(
                        failed_course_code=f_code,
                        failed_course_name=f_course.name,
                        blocked_course_code=target,
                        blocked_course_name=self.catalog.courses[target].name,
                        chain_depth=len(chain) - 1,
                        dependency_chain=chain,
                        dependency_chain_names=[self.catalog.courses[c].name for c in chain],
                        mode=mode,  # type: ignore[arg-type]
                    )
                )
        return blocked

    def _build_unsat_diagnostics(
        self,
        unsat_core_ids: list[str],
        unscheduled: list[str],
        semesters: list[PlannedSemester],
        max_semester: int,
        enforce_term_parity: bool,
        failed_courses: set[str],
        allow_final_year_coreq: bool = False,
    ) -> UnsatDiagnostics:
        reasons: list[str] = []
        hints: list[RemediationHint] = []

        cap_sems = sorted(
            int(cid.split("_")[-1])
            for cid in unsat_core_ids
            if cid.startswith("cap_sem_") and cid.split("_")[-1].isdigit()
        )
        term_codes = [cid.removeprefix("term_") for cid in unsat_core_ids if cid.startswith("term_")]
        prereq_ids = [cid for cid in unsat_core_ids if cid.startswith("prereq_")]
        unavail_ids = [cid for cid in unsat_core_ids if cid.startswith("unavail_")]
        heavy_ids = [cid for cid in unsat_core_ids if cid.startswith("heavy_sem_")]

        if cap_sems:
            sem_labels = ", ".join(f"Sem {s}" for s in cap_sems[:4])
            reasons.append(
                f"Z3 unsat core identified credit-cap bottlenecks on {sem_labels} preventing completion by Semester {max_semester}."
            )
            suggested_caps = {
                s.semester: min(24, s.sks_cap + 4)
                for s in semesters
                if s.semester in cap_sems or (s.sks_cap - s.sks_used < 3)
            }
            if suggested_caps:
                hints.append(
                    RemediationHint(
                        action_type="raise_sks_cap",
                        label="Raise SKS Cap (+4 SKS on tight semesters)",
                        description=f"Increase credit caps on {', '.join(f'Sem {k}' for k in sorted(suggested_caps))} up to 24 SKS.",
                        params={"semester_sks_caps": suggested_caps},
                    )
                )

        if unavail_ids:
            reasons.append(
                f"Unavailable course offering constraint(s) ({', '.join(unavail_ids[:3])}) block scheduling in the required term."
            )

        if heavy_ids:
            reasons.append(
                f"Max heavy-course-per-semester limit ({', '.join(heavy_ids[:3])}) prevented packing all required courses by Semester {max_semester}."
            )

        if prereq_ids or failed_courses:
            if failed_courses:
                f_names = ", ".join(
                    f"{c} ({self.catalog.courses[c].name})" for c in sorted(failed_courses)[:3]
                )
                reasons.append(
                    f"Retaking failed course(s) {f_names} shifts transitive prerequisite chains beyond Semester {max_semester}."
                )
            else:
                reasons.append(
                    f"Prerequisite dependency depth ({len(prereq_ids)} clause(s) in unsat core) exceeds remaining semesters up to Semester {max_semester}."
                )
            if not allow_final_year_coreq:
                hints.append(
                    RemediationHint(
                        action_type="enable_coreq_waiver",
                        label="Allow Final-Year Co-req Waiver",
                        description="Permit taking a course concurrently with its prerequisite in the final 2 semesters (requires academic advisor approval).",
                        params={"allow_final_year_coreq": True},
                    )
                )

        if enforce_term_parity and (term_codes or not reasons):
            reasons.append(
                "Odd/Even (Ganjil/Genap) course offering parity restricts valid semesters for retakes and downstream courses."
            )
            hints.append(
                RemediationHint(
                    action_type="disable_term_parity",
                    label="Relax Odd/Even Offering Parity",
                    description="Allow courses to be scheduled in either Ganjil or Genap semesters (e.g., short/special semester).",
                    params={"enforce_term_parity": False},
                )
            )

        hints.insert(
            0,
            RemediationHint(
                action_type="extend_horizon",
                label=f"Extend Horizon to Semester {max_semester + 2}",
                description=f"Accept the extended {max_semester + 2}-semester Z3 schedule preview shown in amber.",
                params={"max_semester": max_semester + 2},
            ),
        )

        if unscheduled:
            unsched_labels = ", ".join(
                f"{c} ({self.catalog.courses[c].name})" for c in unscheduled[:4] if c in self.catalog.courses
            )
            if len(unscheduled) > 4:
                unsched_labels += f" +{len(unscheduled) - 4} more"
            summary = f"{len(unscheduled)} course(s) could not fit within Semester {max_semester}: {unsched_labels}."
        else:
            summary = f"Constraints are unsatisfiable within Semester {max_semester} ({len(unsat_core_ids)} unsat core constraint(s))."

        return UnsatDiagnostics(
            is_infeasible=True,
            summary=summary,
            unsat_core_ids=unsat_core_ids[:16],
            human_reasons=reasons,
            unscheduled_courses=unscheduled,
            remediation_hints=hints,
        )

    # -----------------------------------------------------------------------
    # Public `ReasoningProvider` Methods
    # -----------------------------------------------------------------------

    def generate_plan(
        self,
        req: PlanGenerateRequest,
        min_semester_override: dict[str, int] | None = None,
        excluded_electives: set[str] | None = None,
        extra_unavailable: list[UnavailableOffering] | None = None,
    ) -> PlanGenerateResponse:
        t0 = time.perf_counter()

        prof = self.catalog.resolve_profession(req.target_profession)
        sec_prof = (
            self.catalog.resolve_profession(req.options.secondary_profession)
            if prof and req.options.secondary_profession
            else None
        )
        if sec_prof and prof and sec_prof.id == prof.id:
            sec_prof = None
        topic = self.catalog.resolve_topic(req.target_topic) if not prof else None

        # Step 1: Neo4j / GDS analytics (earliest_semester + bottleneck counts)
        analytics = self.neo4j.get_analytics()

        # Step 2: Authoritative Prolog FOL inference
        fol = self.prolog.infer(
            transcript=req.transcript,
            profession_id=prof.id if prof else None,
            pass_threshold=req.options.pass_threshold,
            skill_threshold=req.options.skill_threshold,
            retake_weak_courses=req.options.retake_weak_courses,
        )

        # Step 3: Compute elective utility scores (supports Hybrid Primary + Secondary track)
        elective_utilities = self._compute_elective_utilities(
            profession_id=prof.id if prof else None,
            topic_id=topic.id if topic else None,
            has_skill=fol.has_skill,
            passed_all=fol.passed_courses,
            secondary_profession_id=sec_prof.id if sec_prof else None,
        )
        # Mutually-exclusive MK Agama: schedule only the student's selected religion,
        # unless any religion course is already passed/in-progress.
        selected_religion = RELIGION_COURSE_BY_KEY[req.religion]
        religion_satisfied = any(code in fol.passed_courses for code in RELIGION_COURSES)
        religion_excluded = set(RELIGION_COURSES)
        if not religion_satisfied:
            religion_excluded.discard(selected_religion)

        all_excluded = (
            set(req.options.excluded_courses)
            | set(excluded_electives or set())
            | religion_excluded
        )
        for code in all_excluded:
            elective_utilities.pop(code, None)

        mandatory_codes: set[str] = {
            c.code
            for c in self.catalog.courses.values()
            if c.category == "core"
            and c.code not in fol.passed_courses
            and c.code not in RELIGION_COURSES
        }
        mandatory_codes |= {c for c in fol.failed_courses if c not in RELIGION_COURSES}
        if not religion_satisfied:
            mandatory_codes.add(selected_religion)

        # Apply internship semester SKS cap override cleanly
        effective_caps = dict(req.semester_sks_caps)
        if req.options.internship_semester is not None:
            intern_sem = req.options.internship_semester
            base_cap = effective_caps.get(intern_sem, req.default_max_sks)
            effective_caps[intern_sem] = min(base_cap, req.options.internship_sks_cap)

        # Build PlanningConstraints from all 10 extended variables
        unavail_map: dict[str, set[int]] = defaultdict(set)
        for uo in [*req.options.unavailable_offerings, *(extra_unavailable or [])]:
            if uo.course_code in self.catalog.courses:
                unavail_map[uo.course_code].add(uo.semester)

        constraints = PlanningConstraints(
            unavailable_map=dict(unavail_map),
            allow_final_year_coreq=req.options.allow_final_year_coreq,
            min_total_sks=req.options.min_total_sks,
            min_elective_sks=req.options.min_elective_sks,
            workload_strategy=req.options.workload_strategy,
            pinned_courses=set(req.options.pinned_courses),
            excluded_courses=all_excluded,
            max_heavy_courses_per_sem=req.options.max_heavy_courses_per_sem,
            min_semester_override=dict(min_semester_override or {}),
        )

        # Step 4: Pack semesters with Z3 MaxSMT (or Greedy if requested)
        use_z3 = req.options.planner_engine == "z3"
        scheduler = schedule_z3 if use_z3 else schedule_greedy

        primary = scheduler(
            catalog=self.catalog,
            cnf_map=self.cnf_map,
            earliest_map=analytics.earliest_semester,
            mandatory_codes=mandatory_codes,
            elective_utilities=elective_utilities,
            passed_all=set(fol.passed_courses.keys()),
            failed_courses=fol.failed_courses,
            current_semester=req.current_semester,
            max_semester=req.options.max_semester,
            semester_sks_caps=effective_caps,
            default_max_sks=req.default_max_sks,
            enforce_term_parity=req.options.enforce_term_parity,
            min_semester_override=min_semester_override,
            constraints=constraints,
        )

        extended_plan: list[PlannedSemester] | None = None
        unsat_diag: UnsatDiagnostics | None = None
        coreq_warnings = list(primary.coreq_warnings)
        status: str = "optimal"
        notes = list(primary.notes)

        if primary.feasible:
            scheduled_for_explanations = primary.scheduled_sem
        else:
            unsat_diag = self._build_unsat_diagnostics(
                unsat_core_ids=primary.unsat_core_ids,
                unscheduled=primary.unscheduled,
                semesters=primary.semesters,
                max_semester=req.options.max_semester,
                enforce_term_parity=req.options.enforce_term_parity,
                failed_courses=fol.failed_courses,
                allow_final_year_coreq=req.options.allow_final_year_coreq,
            )

            ext_max = max(12, req.options.max_semester + 4)
            ext = scheduler(
                catalog=self.catalog,
                cnf_map=self.cnf_map,
                earliest_map=analytics.earliest_semester,
                mandatory_codes=mandatory_codes,
                elective_utilities=elective_utilities,
                passed_all=set(fol.passed_courses.keys()),
                failed_courses=fol.failed_courses,
                current_semester=req.current_semester,
                max_semester=ext_max,
                semester_sks_caps=effective_caps,
                default_max_sks=req.default_max_sks,
                enforce_term_parity=req.options.enforce_term_parity,
                min_semester_override=min_semester_override,
                constraints=constraints,
            )
            ext_sems = list(ext.semesters)
            while ext_sems and ext_sems[-1].semester > req.options.max_semester and not ext_sems[-1].courses:
                ext_sems.pop()
            for s in ext_sems:
                if s.semester > req.options.max_semester:
                    s.is_overflow = True
                    for pc in s.courses:
                        pc.is_overflow = True

            extended_plan = ext_sems
            scheduled_for_explanations = ext.scheduled_sem
            coreq_warnings = list(ext.coreq_warnings)
            status = "extended" if ext.feasible else "infeasible"
            notes.extend(ext.notes)

        explanations = self._build_explanations(
            scheduled_sem=scheduled_for_explanations,
            elective_utilities=elective_utilities,
            passed_all=fol.passed_courses,
            failed_courses=fol.failed_courses,
            profession_id=prof.id if prof else None,
        )

        skill_summary = self._build_skill_summary(
            profession_id=prof.id if prof else None,
            topic_id=topic.id if topic else None,
            has_skill=fol.has_skill,
            weak_skill=fol.weak_skill,
            passed_all=fol.passed_courses,
            planned_codes=set(scheduled_for_explanations.keys()),
        )

        blocked_courses = self._build_blocked_info(fol.failed_courses)
        multi_track = self._build_multi_track_advisory(
            has_skill=fol.has_skill,
            weak_skill=fol.weak_skill,
            passed_all=fol.passed_courses,
            primary_prof_id=prof.id if prof else None,
        )

        cnf_trace = [
            f"CNF({code}): {self.cnf_map[code].format_cnf()}"
            for code in sorted(scheduled_for_explanations.keys())
            if code in self.cnf_map and self.cnf_map[code].clauses
        ][:12]

        cypher_queries = list(analytics.queries_used)
        if prof:
            cypher_queries.insert(
                0,
                Q1_PROFESSION_CLOSURE.replace("$prof_id", f"'{prof.id}'"),
            )

        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        notes.extend(
            [
                f"Inference backend: {fol.backend}; Graph analytics: {analytics.source}; Strategy: {req.options.workload_strategy}.",
                f"SymPy normalized {sum(1 for c in self.cnf_map.values() if c.clauses)} prerequisite formulas into CNF.",
                f"Dual grade policy: pass >= {req.options.pass_threshold}, skill mastery >= {req.options.skill_threshold}.",
                (
                    "Religion requirement already satisfied by a passed religion course; no additional MK Agama scheduled."
                    if religion_satisfied
                    else f"Religion requirement: {selected_religion} ({req.religion}) is the only MK Agama scheduled; the other 5 are mutually exclusive."
                ),
            ]
        )
        if coreq_warnings:
            notes.append(f"Final-year co-requisite waiver applied on {len(coreq_warnings)} course pair(s) (advisor approval required).")

        trace = ReasoningTrace(
            provider=f"HybridReasoningEngine (Prolog={fol.backend}, SymPy CNF, {primary.engine_used}, Graph={analytics.source})",
            engine_used=primary.engine_used,
            solve_time_ms=elapsed_ms,
            prolog_derivations=fol.derivations,
            sympy_cnf_clauses=cnf_trace,
            cypher_queries=cypher_queries,
            notes=notes,
        )

        return PlanGenerateResponse(
            status=status,  # type: ignore[arg-type]
            current_semester=req.current_semester,
            target_profession=(
                ProfessionSummary(id=prof.id, name=prof.name, esco_code=prof.esco_code)
                if prof
                else None
            ),
            secondary_profession=(
                ProfessionSummary(id=sec_prof.id, name=sec_prof.name, esco_code=sec_prof.esco_code)
                if sec_prof
                else None
            ),
            target_topic=TopicSummary(id=topic.id, name=topic.name) if topic else None,
            semesters=primary.semesters,
            explanations=explanations,
            skill_summary=skill_summary,
            blocked_courses=blocked_courses,
            coreq_warnings=coreq_warnings,
            multi_track_advisory=multi_track,
            unsat_diagnostics=unsat_diag,
            extended_plan=extended_plan,
            reasoning_trace=trace,
        )

    def simulate_what_if(self, req: WhatIfRequest) -> WhatIfResponse:
        t0 = time.perf_counter()

        baseline_req = PlanGenerateRequest(
            current_semester=req.current_semester,
            transcript=list(req.transcript),
            target_profession=req.target_profession,
            target_topic=req.target_topic,
            religion=req.religion,
            semester_sks_caps=dict(req.semester_sks_caps),
            default_max_sks=req.default_max_sks,
            options=req.options,
        )
        baseline_resp = self.generate_plan(baseline_req)
        baseline_active = baseline_resp.extended_plan or baseline_resp.semesters
        baseline_map: dict[str, int] = {
            pc.code: s.semester for s in baseline_active for pc in s.courses
        }

        sim_fail_or_skip_codes = {
            sf.course_code for sf in req.simulated_failures if sf.mode in {"fail", "skip"}
        }
        modified_transcript = [
            e for e in req.transcript if e.course_code not in sim_fail_or_skip_codes
        ]
        min_override: dict[str, int] = {}
        excluded_electives: set[str] = set()
        extra_unavailable: list[UnavailableOffering] = []
        sim_failed_set: set[str] = set()
        mode_map: dict[str, str] = {}
        fail_event_count = 0

        for sf in req.simulated_failures:
            if sf.course_code not in self.catalog.courses:
                continue
            course = self.catalog.courses[sf.course_code]
            if sf.mode == "unavailable":
                target_sem = sf.semester or baseline_map.get(sf.course_code) or (req.current_semester + 1)
                extra_unavailable.append(
                    UnavailableOffering(course_code=sf.course_code, semester=target_sem)
                )
                continue

            sim_failed_set.add(sf.course_code)
            mode_map[sf.course_code] = sf.mode
            if sf.mode == "fail":
                fail_event_count += 1

            if sf.course_code in baseline_map:
                t0_sem = baseline_map[sf.course_code]
                if sf.mode == "skip" and course.category == "elective":
                    excluded_electives.add(sf.course_code)
                else:
                    step = 2 if (req.options.enforce_term_parity and course.offered_term != "both") else 1
                    min_override[sf.course_code] = t0_sem + step
            else:
                if sf.mode == "fail":
                    modified_transcript.append(
                        TranscriptEntry(
                            course_code=sf.course_code,
                            grade="E",
                            semester=course.default_semester,
                            status="FAILED",
                        )
                    )
                else:
                    if course.category == "elective":
                        excluded_electives.add(sf.course_code)

        # Apply IPS credit penalty to next semester SKS cap when courses are failed
        next_sem = req.current_semester + 1
        revised_caps = dict(req.semester_sks_caps)
        cap_before = revised_caps.get(next_sem, req.default_max_sks)
        cap_after = cap_before
        if req.next_semester_sks_cap_override is not None:
            cap_after = req.next_semester_sks_cap_override
            revised_caps[next_sem] = cap_after
        elif req.ips_sks_penalty > 0 and fail_event_count > 0:
            cap_after = max(12, cap_before - req.ips_sks_penalty * fail_event_count)
            revised_caps[next_sem] = cap_after

        revised_req = PlanGenerateRequest(
            current_semester=req.current_semester,
            transcript=modified_transcript,
            target_profession=req.target_profession,
            target_topic=req.target_topic,
            religion=req.religion,
            semester_sks_caps=revised_caps,
            default_max_sks=req.default_max_sks,
            options=req.options,
        )
        revised_resp = self.generate_plan(
            revised_req,
            min_semester_override=min_override,
            excluded_electives=excluded_electives,
            extra_unavailable=extra_unavailable,
        )
        revised_active = revised_resp.extended_plan or revised_resp.semesters
        revised_map: dict[str, int] = {
            pc.code: s.semester for s in revised_active for pc in s.courses
        }

        for s in revised_active:
            for pc in s.courses:
                if pc.code in sim_failed_set and mode_map.get(pc.code) == "fail":
                    pc.is_retake = True
                    pc.reason_tag = "Simulated retake"

        base_grad = max((s.semester for s in baseline_active if s.courses), default=req.current_semester)
        rev_grad = max((s.semester for s in revised_active if s.courses), default=req.current_semester)
        delay = max(0, rev_grad - base_grad)

        all_codes = sorted(
            set(baseline_map.keys()) | set(revised_map.keys()),
            key=lambda c: (baseline_map.get(c, 99), revised_map.get(c, 99), c),
        )
        diffs: list[CourseSemesterDiff] = []
        for code in all_codes:
            b_sem = baseline_map.get(code)
            r_sem = revised_map.get(code)
            if b_sem is None and r_sem is not None:
                change = "retake_added" if code in sim_failed_set else "added"
                delta = None
            elif b_sem is not None and r_sem is None:
                change = "dropped"
                delta = None
            elif b_sem is not None and r_sem is not None:
                delta = r_sem - b_sem
                if delta > 0:
                    change = "delayed"
                elif delta < 0:
                    change = "moved_earlier"
                else:
                    change = "unchanged"
            else:
                continue

            if change != "unchanged":
                diffs.append(
                    CourseSemesterDiff(
                        course_code=code,
                        course_name=self.catalog.courses[code].name,
                        baseline_semester=b_sem,
                        revised_semester=r_sem,
                        delta_semesters=delta,
                        change_type=change,  # type: ignore[arg-type]
                    )
                )

        blocked = self._build_blocked_info(sim_failed_set, mode_map=mode_map)
        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)

        notes = [
            f"Simulated {len(req.simulated_failures)} event(s) with Z3 replanning.",
            f"Blocked {len(blocked)} downstream dependency relation(s); graduation delay = +{delay} semester(s).",
        ]
        if cap_after != cap_before:
            notes.append(f"IPS penalty reduced Semester {next_sem} credit cap: {cap_before} -> {cap_after} SKS.")
        if extra_unavailable:
            notes.append(
                "Unavailable offerings applied: "
                + ", ".join(f"{u.course_code} (Sem {u.semester})" for u in extra_unavailable)
            )

        trace = ReasoningTrace(
            provider="HybridReasoningEngine (Z3 What-If Cascade Replanner)",
            engine_used=f"{revised_resp.reasoning_trace.engine_used}_what_if",
            solve_time_ms=elapsed_ms,
            prolog_derivations=[
                f"blocked(student, '{b.failed_course_code}', '{b.blocked_course_code}') [depth={b.chain_depth}]"
                for b in blocked[:10]
            ],
            sympy_cnf_clauses=revised_resp.reasoning_trace.sympy_cnf_clauses,
            cypher_queries=[
                Q5_WHAT_IF_CHAINS.replace("$failed_code", f"'{sf.course_code}'")
                for sf in req.simulated_failures
                if sf.mode != "unavailable"
            ],
            notes=notes,
        )

        return WhatIfResponse(
            baseline_status=baseline_resp.status,
            revised_status=revised_resp.status,
            simulated_failures=req.simulated_failures,
            blocked_courses=blocked,
            baseline_graduation_semester=base_grad,
            revised_graduation_semester=rev_grad,
            graduation_delay_semesters=delay,
            next_semester_cap_before=cap_before,
            next_semester_cap_after=cap_after,
            coreq_warnings=revised_resp.coreq_warnings,
            baseline_vs_revised_diff=diffs,
            baseline_plan=baseline_active,
            revised_plan=revised_active,
            unsat_diagnostics=revised_resp.unsat_diagnostics,
            reasoning_trace=trace,
        )

    def compare_readiness(self, req: ReadinessCompareRequest) -> ReadinessCompareResponse:
        fol = self.prolog.infer(
            transcript=req.transcript,
            profession_id=None,
            pass_threshold=req.pass_threshold,
            skill_threshold=req.skill_threshold,
        )

        electives_by_prof: dict[str, list[str]] = {}
        cards: list[ProfessionReadinessCard] = []
        catalog_items = {c.code: c for c in self.catalog.to_catalog_response().courses}

        for prof in sorted(self.catalog.professions.values(), key=lambda p: p.id):
            utils = self._compute_elective_utilities(prof.id, None, fol.has_skill, fol.passed_courses)
            rec_codes = [
                code
                for code, _ in sorted(
                    utils.items(),
                    key=lambda kv: (-kv[1][0], self.catalog.courses[kv[0]].default_semester, kv[0]),
                )
            ]
            electives_by_prof[prof.id] = rec_codes

        for prof in sorted(self.catalog.professions.values(), key=lambda p: p.id):
            summary = self._build_skill_summary(
                profession_id=prof.id,
                topic_id=None,
                has_skill=fol.has_skill,
                weak_skill=fol.weak_skill,
                passed_all=fol.passed_courses,
                planned_codes=set(electives_by_prof[prof.id]),
            )
            others = set()
            for other_id, codes in electives_by_prof.items():
                if other_id != prof.id:
                    others.update(codes)
            unique_codes = [c for c in electives_by_prof[prof.id] if c not in others]

            cards.append(
                ProfessionReadinessCard(
                    profession_id=prof.id,
                    profession_name=prof.name,
                    esco_code=prof.esco_code,
                    readiness_pct=summary.readiness_pct,
                    essential_covered_pct=summary.essential_covered_pct,
                    mastered_skills=summary.mastered,
                    weak_skills=summary.weak,
                    missing_skills=summary.missing,
                    recommended_electives=[catalog_items[c] for c in electives_by_prof[prof.id]],
                    unique_electives=unique_codes,
                )
            )

        prof_list = sorted(self.catalog.professions.values(), key=lambda p: p.id)
        matrix: list[PairwiseCourseDiff] = []
        for i in range(len(prof_list)):
            for j in range(i + 1, len(prof_list)):
                pa, pb = prof_list[i], prof_list[j]
                set_a = set(electives_by_prof[pa.id])
                set_b = set(electives_by_prof[pb.id])
                only_a = sorted(set_a - set_b)
                only_b = sorted(set_b - set_a)
                sym_diff = len(only_a) + len(only_b)
                matrix.append(
                    PairwiseCourseDiff(
                        profession_a_id=pa.id,
                        profession_a_name=pa.name,
                        profession_b_id=pb.id,
                        profession_b_name=pb.name,
                        only_in_a=only_a,
                        only_in_b=only_b,
                        symmetric_diff_count=sym_diff,
                        meets_target=sym_diff >= 3,
                    )
                )

        return ReadinessCompareResponse(
            professions=cards,
            pairwise_course_diff_matrix=matrix,
        )

    def explore_topic(
        self,
        topic_id: str,
        transcript: list[TranscriptEntry] | None = None,
        skill_threshold: Grade = "B",
        pass_threshold: Grade = "C",
    ) -> TopicExploreResponse:
        topic_rec = self.catalog.resolve_topic(topic_id)
        if not topic_rec:
            raise KeyError(f"Topic '{topic_id}' not found")

        subtopic_ids = self.catalog.get_subtopic_ids(topic_rec.id)
        subtopic_set = set(subtopic_ids)

        fol = self.prolog.infer(
            transcript=transcript or [],
            profession_id=None,
            pass_threshold=pass_threshold,
            skill_threshold=skill_threshold,
        )
        has_transcript = bool(transcript)

        skills_out: list[TopicSkillDetail] = []
        for s in sorted(self.catalog.skills.values(), key=lambda x: x.id):
            if s.topic_id not in subtopic_set:
                continue
            if not has_transcript:
                st = "unassessed"
            elif s.id in fol.has_skill:
                st = "mastered"
            elif s.id in fol.weak_skill:
                st = "weak"
            else:
                st = "missing"
            profs = sorted(
                {
                    self.catalog.professions[e.profession_id].name
                    for e in self.catalog.required_by_skill.get(s.id, [])
                }
            )
            skills_out.append(
                TopicSkillDetail(
                    id=s.id,
                    name=s.name,
                    display_name=s.display_name,
                    esco_uri=s.esco_uri,
                    topic_id=s.topic_id,
                    status=st,  # type: ignore[arg-type]
                    professions=profs,
                )
            )

        courses_out: list[TopicCourseDetail] = []
        for c in sorted(self.catalog.courses.values(), key=lambda x: (x.default_semester, x.code)):
            covers_topic = any(t in subtopic_set for t in c.topics)
            teaches_topic_skill = any(
                self.catalog.skills[e.skill_id].topic_id in subtopic_set
                for e in self.catalog.teaches_by_course.get(c.code, [])
            )
            if not (covers_topic or teaches_topic_skill):
                continue

            if c.code in fol.mastered_courses:
                c_status = "passed"
            elif c.code in fol.weak_courses:
                c_status = "weak"
            elif c.code in fol.failed_courses:
                c_status = "failed"
            elif c.code in fol.eligible_courses:
                c_status = "eligible"
            else:
                c_status = "locked"

            courses_out.append(
                TopicCourseDetail(
                    code=c.code,
                    name=c.name,
                    credits=c.credits,
                    default_semester=c.default_semester,
                    offered_term=c.offered_term,
                    category=c.category,
                    prerequisite_depth=c.earliest_semester - 1,
                    prerequisites=list(c.prerequisites),
                    teaches_skills=[
                        self.catalog.skills[e.skill_id].display_name
                        for e in self.catalog.teaches_by_course.get(c.code, [])
                    ],
                    student_status=c_status,  # type: ignore[arg-type]
                )
            )

        tree_nodes = {n.id: n for n in self._flatten_topics(self.catalog.build_topic_tree())}
        root_node = tree_nodes[topic_rec.id]
        sub_nodes = [
            tree_nodes[tid]
            for tid in subtopic_ids
            if tid != topic_rec.id and tid in tree_nodes
        ]

        return TopicExploreResponse(
            topic=root_node,
            subtopics=sub_nodes,
            skills=skills_out,
            courses=courses_out,
        )

    def _flatten_topics(self, nodes: list[TopicNode]) -> list[TopicNode]:
        out: list[TopicNode] = []
        for n in nodes:
            out.append(n)
            out.extend(self._flatten_topics(n.children))
        return out

    def get_course_graph(
        self,
        course_code: str,
        profession_id: str | None = None,
    ) -> CourseGraphResponse:
        if course_code not in self.catalog.courses:
            raise KeyError(f"Course '{course_code}' not found")

        course = self.catalog.courses[course_code]
        prof = self.catalog.resolve_profession(profession_id)
        nodes: dict[str, GraphNode] = {}
        edges: list[GraphEdge] = []

        nodes[course.code] = GraphNode(
            id=course.code,
            label=f"{course.code}\n{course.name}",
            node_type="target_course",
            metadata={
                "code": course.code,
                "name": course.name,
                "credits": course.credits,
                "semester": course.default_semester,
                "offered_term": course.offered_term,
                "category": course.category,
                "source": course.source,
            },
        )

        ancestors = set(self.catalog.get_transitive_prereqs(course.code))
        for pre_code in ancestors:
            pc = self.catalog.courses[pre_code]
            nodes[pre_code] = GraphNode(
                id=pre_code,
                label=f"{pc.code}\n{pc.name}",
                node_type="prereq",
                metadata={
                    "code": pc.code,
                    "name": pc.name,
                    "credits": pc.credits,
                    "semester": pc.default_semester,
                    "category": pc.category,
                    "source": pc.source,
                },
            )

        relevant_courses = ancestors | {course.code}
        for tgt in sorted(relevant_courses):
            for src in self.catalog.prereq_parents.get(tgt, []):
                if src in relevant_courses:
                    prov = self.catalog.courses[tgt].prereq_sources.get(
                        src, "ITS Informatics Curriculum 2023"
                    )
                    edges.append(
                        GraphEdge(
                            id=f"pre_{src}_{tgt}",
                            source=src,
                            target=tgt,
                            relation="PREREQUISITE_OF",
                            label="PREREQUISITE_OF",
                            provenance=prov,
                        )
                    )

        for t_edge in self.catalog.teaches_by_course.get(course.code, []):
            skill = self.catalog.skills[t_edge.skill_id]
            nodes[skill.id] = GraphNode(
                id=skill.id,
                label=skill.display_name,
                node_type="skill",
                metadata={
                    "id": skill.id,
                    "name": skill.name,
                    "esco_uri": skill.esco_uri,
                    "source": skill.source,
                },
            )
            edges.append(
                GraphEdge(
                    id=f"teaches_{course.code}_{skill.id}",
                    source=course.code,
                    target=skill.id,
                    relation="TEACHES_SKILL",
                    label=f"TEACHES ({t_edge.level})",
                    provenance=t_edge.source,
                    metadata={
                        "level": t_edge.level,
                        "advisor_reviewed": t_edge.advisor_reviewed,
                    },
                )
            )

            for r_edge in self.catalog.required_by_skill.get(skill.id, []):
                if prof and r_edge.profession_id != prof.id:
                    continue
                p_rec = self.catalog.professions[r_edge.profession_id]
                nodes[p_rec.id] = GraphNode(
                    id=p_rec.id,
                    label=p_rec.name,
                    node_type="profession",
                    metadata={
                        "id": p_rec.id,
                        "name": p_rec.name,
                        "esco_code": p_rec.esco_code,
                        "source": p_rec.source,
                    },
                )
                edges.append(
                    GraphEdge(
                        id=f"req_{skill.id}_{p_rec.id}",
                        source=skill.id,
                        target=p_rec.id,
                        relation="REQUIRED_FOR",
                        label=f"REQUIRED ({r_edge.importance}, w={r_edge.combined_weight:.2f})",
                        provenance=r_edge.source,
                        metadata={
                            "importance": r_edge.importance,
                            "combined_weight": r_edge.combined_weight,
                            "job_freq_count": r_edge.job_freq_count,
                        },
                    )
                )

        if not self.catalog.teaches_by_course.get(course.code):
            for tid in course.topics:
                t_rec = self.catalog.topics[tid]
                nodes[f"TOPIC_{tid}"] = GraphNode(
                    id=f"TOPIC_{tid}",
                    label=t_rec.name,
                    node_type="topic",
                    metadata={"id": tid, "name": t_rec.name},
                )
                edges.append(
                    GraphEdge(
                        id=f"covers_{course.code}_{tid}",
                        source=course.code,
                        target=f"TOPIC_{tid}",
                        relation="COVERS",
                        label="COVERS",
                        provenance=course.source,
                    )
                )

        summary = (
            f"{course.code} ({course.name}) has {len(ancestors)} transitive prerequisite(s), "
            f"teaches {len(self.catalog.teaches_by_course.get(course.code, []))} mapped ESCO skill(s), "
            f"and unlocks {course.downstream_count} downstream course(s)."
        )

        return CourseGraphResponse(
            course_code=course.code,
            course_name=course.name,
            profession_id=prof.id if prof else None,
            nodes=list(nodes.values()),
            edges=edges,
            summary=summary,
        )

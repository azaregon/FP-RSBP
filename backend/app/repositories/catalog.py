"""Catalog repository loading real ITS Informatics data from `import/*.csv`.

Implements PRD Section 6.2 safe schema defaults so Layer 3 works immediately
with the baseline `azaregon/FP-RSBP` CSVs and seamlessly adopts enriched
Layer 1 columns (`offered_term`, `source`, `job_freq_count`, `combined_weight`,
`level`, `prereq_expr`, `advisor_reviewed`) once added by Ananda.
"""

from __future__ import annotations

import csv
from collections import defaultdict, deque
from dataclasses import dataclass, field
from pathlib import Path

from app.models.schemas import (
    CatalogResponse,
    CourseCatalogItem,
    CourseCategory,
    Importance,
    OfferedTerm,
    ProfessionCatalogItem,
    ProfessionSkillRequirement,
    SkillCatalogItem,
    SkillLevel,
    StudentPreset,
    TopicNode,
    TranscriptEntry,
)


def _format_skill_display(raw: str) -> str:
    special = {
        "sql": "SQL",
        "ui": "UI",
        "ux": "UX",
        "ai": "AI",
        "os": "OS",
        "oop": "OOP",
        "and": "&",
    }
    words = raw.replace("-", "_").split("_")
    out: list[str] = []
    for w in words:
        lw = w.lower()
        if lw in special:
            out.append(special[lw])
        else:
            out.append(w.capitalize())
    return " ".join(out)


def _parse_bool(val: str | None, default: bool = True) -> bool:
    if val is None or val.strip() == "":
        return default
    return val.strip().lower() in {"1", "true", "yes", "y"}


def _default_offered_term(default_semester: int) -> OfferedTerm:
    return "odd" if default_semester % 2 == 1 else "even"


@dataclass
class CourseRecord:
    code: str
    name: str
    credits: int
    default_semester: int
    category: CourseCategory
    offered_term: OfferedTerm
    prereq_expr: str | None
    source: str
    min_semester: int = 0
    min_credits: int = 0
    prerequisites: list[str] = field(default_factory=list)
    prereq_sources: dict[str, str] = field(default_factory=dict)
    topics: list[str] = field(default_factory=list)
    skills: list[str] = field(default_factory=list)
    earliest_semester: int = 1
    downstream_count: int = 0
    is_bottleneck: bool = False


@dataclass
class SkillRecord:
    id: str
    name: str
    display_name: str
    esco_uri: str
    topic_id: str
    source: str


@dataclass
class TeachesEdge:
    course_code: str
    skill_id: str
    level: SkillLevel
    source: str
    advisor_reviewed: bool


@dataclass
class RequiredForEdge:
    skill_id: str
    profession_id: str
    importance: Importance
    esco_weight: float
    job_freq_count: int
    combined_weight: float
    source: str


@dataclass
class ProfessionRecord:
    id: str
    name: str
    esco_code: str
    source: str


@dataclass
class TopicRecord:
    id: str
    name: str
    parent_topic_id: str | None


class CatalogRepository:
    """In-memory graph catalog backed by `import/*.csv`."""

    def __init__(self, data_dir: Path) -> None:
        self.data_dir = Path(data_dir)
        self.courses: dict[str, CourseRecord] = {}
        self.skills: dict[str, SkillRecord] = {}
        self.professions: dict[str, ProfessionRecord] = {}
        self.topics: dict[str, TopicRecord] = {}
        self.teaches: list[TeachesEdge] = []
        self.teaches_by_course: dict[str, list[TeachesEdge]] = defaultdict(list)
        self.teaches_by_skill: dict[str, list[TeachesEdge]] = defaultdict(list)
        self.required_for: list[RequiredForEdge] = []
        self.required_by_profession: dict[str, list[RequiredForEdge]] = defaultdict(list)
        self.required_by_skill: dict[str, list[RequiredForEdge]] = defaultdict(list)
        self.prereq_children: dict[str, list[str]] = defaultdict(list)
        self.prereq_parents: dict[str, list[str]] = defaultdict(list)
        self.presets: list[StudentPreset] = []
        self.has_cycles: bool = False
        self.downstream_map: dict[str, set[str]] = {}

        self._load_all()

    def _read_csv(self, filename: str) -> list[dict[str, str]]:
        path = self.data_dir / filename
        if not path.exists():
            return []
        with path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            return [
                {k.strip(): (v.strip() if isinstance(v, str) else "") for k, v in row.items() if k}
                for row in reader
            ]

    def _load_all(self) -> None:
        self._load_topics()
        self._load_courses()
        self._load_prerequisites()
        self._load_course_topics()
        self._load_skills()
        self._load_professions()
        self._load_teaches_skill()
        self._load_required_for()
        self._compute_dag_metrics()
        self._load_presets()

    def _load_topics(self) -> None:
        for row in self._read_csv("topics.csv"):
            tid = row.get("id", "")
            if not tid:
                continue
            parent = row.get("parent_topic_id") or row.get("parent_topic") or None
            self.topics[tid] = TopicRecord(
                id=tid,
                name=row.get("name", tid),
                parent_topic_id=parent if parent else None,
            )

        # Optional enriched topic_hierarchy.csv support
        for row in self._read_csv("topic_hierarchy.csv"):
            child = row.get("child_topic_id") or row.get("subtopic_id") or ""
            parent = row.get("parent_topic_id") or ""
            if child in self.topics and parent in self.topics:
                self.topics[child].parent_topic_id = parent

    def _load_courses(self) -> None:
        for row in self._read_csv("courses.csv"):
            code = row.get("code", "")
            if not code:
                continue
            default_sem = int(row.get("default_semester") or row.get("semester") or 1)
            raw_cat = (row.get("category") or row.get("type") or "core").lower()
            category: CourseCategory = "elective" if raw_cat == "elective" else "core"

            raw_term = (row.get("offered_term") or "").lower()
            if raw_term in {"odd", "even", "both"}:
                offered_term: OfferedTerm = raw_term  # type: ignore[assignment]
            else:
                offered_term = _default_offered_term(default_sem)

            prereq_expr = row.get("prereq_expr") or None
            source = row.get("source") or "ITS Informatics Curriculum Handbook 2023"
            min_sem = int(row.get("min_semester") or 0)
            min_cred = int(row.get("min_credits") or 0)

            self.courses[code] = CourseRecord(
                code=code,
                name=row.get("name", code),
                credits=int(row.get("credits") or 3),
                default_semester=default_sem,
                category=category,
                offered_term=offered_term,
                prereq_expr=prereq_expr,
                source=source,
                min_semester=min_sem,
                min_credits=min_cred,
            )

    def _load_prerequisites(self) -> None:
        for row in self._read_csv("prerequisites.csv"):
            pre = row.get("prereq_code", "")
            nxt = row.get("course_code", "")
            if pre not in self.courses or nxt not in self.courses:
                continue
            if pre not in self.prereq_parents[nxt]:
                self.prereq_parents[nxt].append(pre)
                self.courses[nxt].prerequisites.append(pre)
            if nxt not in self.prereq_children[pre]:
                self.prereq_children[pre].append(nxt)
            src = row.get("source") or "ITS Informatics Curriculum 2023 (Prerequisite Matrix)"
            self.courses[nxt].prereq_sources[pre] = src

        # Deterministic ordering
        for code, rec in self.courses.items():
            rec.prerequisites.sort()
            self.prereq_parents[code].sort()
            self.prereq_children[code].sort()

    def _load_course_topics(self) -> None:
        for row in self._read_csv("course_topics.csv"):
            code = row.get("course_code", "")
            tid = row.get("topic_id", "")
            if code in self.courses and tid in self.topics:
                if tid not in self.courses[code].topics:
                    self.courses[code].topics.append(tid)

    def _load_skills(self) -> None:
        for row in self._read_csv("skills.csv"):
            sid = row.get("id", "")
            if not sid:
                continue
            name = row.get("name", sid)
            pref_label = row.get("pref_label", "")
            display_name = pref_label.strip().capitalize() if pref_label.strip() else _format_skill_display(name)
            self.skills[sid] = SkillRecord(
                id=sid,
                name=name,
                display_name=display_name,
                esco_uri=row.get("esco_uri", ""),
                topic_id=row.get("topic_id", ""),
                source=row.get("source") or "ESCO v1.2.1",
            )

    def _load_professions(self) -> None:
        for row in self._read_csv("professions.csv"):
            pid = row.get("id", "")
            if not pid:
                continue
            self.professions[pid] = ProfessionRecord(
                id=pid,
                name=row.get("name", pid),
                esco_code=row.get("esco_code", ""),
                source=row.get("source") or f"ESCO v1.2.1 ({row.get('esco_code', '')}) & 10 ID Job Postings",
            )

    def _load_teaches_skill(self) -> None:
        for row in self._read_csv("teaches_skill.csv"):
            code = row.get("course_code", "")
            sid = row.get("skill_id", "")
            if code not in self.courses or sid not in self.skills:
                continue
            raw_level = (row.get("level") or "practised").lower()
            level: SkillLevel = (
                raw_level  # type: ignore[assignment]
                if raw_level in {"introduced", "practised", "mastered"}
                else "practised"
            )
            course = self.courses[code]
            source = row.get("source") or f"RPS {code} — {course.name} (Informatics ITS)"
            advisor_reviewed = _parse_bool(row.get("advisor_reviewed"), default=True)

            edge = TeachesEdge(
                course_code=code,
                skill_id=sid,
                level=level,
                source=source,
                advisor_reviewed=advisor_reviewed,
            )
            self.teaches.append(edge)
            self.teaches_by_course[code].append(edge)
            self.teaches_by_skill[sid].append(edge)
            if sid not in course.skills:
                course.skills.append(sid)

    def _load_required_for(self) -> None:
        # Optional v2 job posting demand aggregation: count job mentions per (skill_id, profession_id)
        job_to_prof: dict[str, str] = {}
        for row in self._read_csv("job_for_profession.csv"):
            jid = row.get("job_id", "")
            pid = row.get("profession_id", "")
            if jid and pid:
                job_to_prof[jid] = pid

        job_skill_counts: dict[tuple[str, str], int] = defaultdict(int)
        for row in self._read_csv("job_requires_skill.csv"):
            jid = row.get("job_id", "")
            sid = row.get("skill_id", "")
            pid = job_to_prof.get(jid)
            if pid and sid:
                job_skill_counts[(sid, pid)] += 1

        for row in self._read_csv("required_for.csv"):
            sid = row.get("skill_id", "")
            pid = row.get("profession_id", "")
            if sid not in self.skills or pid not in self.professions:
                continue

            raw_imp = (row.get("importance") or row.get("esco_weight") or "essential").lower()
            importance: Importance = "optional" if raw_imp == "optional" else "essential"
            esco_weight = 1.0 if importance == "essential" else 0.5

            raw_freq = row.get("job_freq_count")
            raw_combined = row.get("combined_weight") or row.get("weight")
            counted_jobs = job_skill_counts.get((sid, pid), 0)

            if raw_freq:
                job_freq = max(0, min(10, int(raw_freq)))
                combined_weight = (
                    float(raw_combined)
                    if row.get("combined_weight")
                    else round(0.6 * esco_weight + 0.4 * (job_freq / 10.0), 4)
                )
            elif counted_jobs > 0:
                job_freq = max(1, min(10, counted_jobs))
                combined_weight = (
                    round(float(raw_combined), 4)
                    if raw_combined
                    else round(0.6 * esco_weight + 0.4 * (job_freq / 10.0), 4)
                )
            elif raw_combined:
                combined_weight = round(float(raw_combined), 4)
                inferred_freq = round(((combined_weight - 0.6 * esco_weight) / 0.4) * 10)
                job_freq = max(1, min(10, inferred_freq))
            else:
                job_freq = 8 if importance == "essential" else 5
                combined_weight = round(0.6 * esco_weight + 0.4 * (job_freq / 10.0), 4)

            prof = self.professions[pid]
            source = (
                row.get("source")
                or f"ESCO v1.2.1 ({prof.esco_code}) & ID Job Postings ({job_freq}/10 postings)"
            )

            edge = RequiredForEdge(
                skill_id=sid,
                profession_id=pid,
                importance=importance,
                esco_weight=esco_weight,
                job_freq_count=job_freq,
                combined_weight=combined_weight,
                source=source,
            )
            self.required_for.append(edge)
            self.required_by_profession[pid].append(edge)
            self.required_by_skill[sid].append(edge)

    def _compute_dag_metrics(self) -> None:
        # Topological sort + longest path (earliest semester, Cypher Q2 / GDS equivalent)
        in_degree = {c: len(self.prereq_parents[c]) for c in self.courses}
        queue = deque(sorted(c for c, deg in in_degree.items() if deg == 0))
        earliest = {c: 1 for c in self.courses}
        visited = 0

        while queue:
            u = queue.popleft()
            visited += 1
            for v in self.prereq_children[u]:
                earliest[v] = max(earliest[v], earliest[u] + 1)
                in_degree[v] -= 1
                if in_degree[v] == 0:
                    queue.append(v)

        self.has_cycles = visited != len(self.courses)

        # Transitive downstream reach (bottleneck risk scoring, Q5 equivalent)
        for code in self.courses:
            seen: set[str] = set()
            stack = list(self.prereq_children[code])
            while stack:
                nxt = stack.pop()
                if nxt not in seen:
                    seen.add(nxt)
                    stack.extend(self.prereq_children[nxt])
            self.downstream_map[code] = seen
            self.courses[code].earliest_semester = max(earliest[code], self.courses[code].min_semester)
            self.courses[code].downstream_count = len(seen)
            self.courses[code].is_bottleneck = len(seen) >= 4

    def _load_presets(self) -> None:
        transcript_rows = self._read_csv("transcripts.csv")
        by_student: dict[str, list[TranscriptEntry]] = defaultdict(list)
        for row in transcript_rows:
            sid = row.get("student_id", "")
            code = row.get("course_code", "")
            grade = row.get("grade", "B")
            status = row.get("status") or ("FAILED" if grade in {"D", "E"} else "PASSED")
            if not sid or code not in self.courses:
                continue
            sem = int(row["semester"]) if row.get("semester") else self.courses[code].default_semester
            by_student[sid].append(
                TranscriptEntry(
                    course_code=code,
                    grade=grade,  # type: ignore[arg-type]
                    semester=sem,
                    status=status,  # type: ignore[arg-type]
                )
            )

        preset_meta: dict[str, tuple[str, str]] = {
            "STU_RANI": (
                "PROF_DS",
                "Sem 3 student targeting Data Scientist — failed Aljabar Linier (E), blocking Komputasi Kuantum via its retake chain.",
            ),
            "STU_BUDI": (
                "PROF_CS",
                "Sem 4 student targeting Cybersecurity Analyst — strong OS & Networking foundation ready for security electives.",
            ),
            "STU_SARI": (
                "PROF_WD",
                "Sem 4 student targeting Web Developer — passed Pemrograman Web & OOP (A), ready for software architecture track.",
            ),
        }

        for row in self._read_csv("students.csv"):
            sid = row.get("id", "")
            if not sid:
                continue
            suggested_prof, desc = preset_meta.get(
                sid,
                ("PROF_DS", f"Seeded fictional student persona (Semester {row.get('current_semester', '3')})."),
            )
            self.presets.append(
                StudentPreset(
                    id=sid,
                    name=row.get("name", sid),
                    description=desc,
                    current_semester=int(row.get("current_semester") or 3),
                    max_credits=int(row.get("max_credits") or 24),
                    suggested_profession=suggested_prof,
                    transcript=by_student.get(sid, []),
                )
            )

    # -----------------------------------------------------------------------
    # Helper Lookups
    # -----------------------------------------------------------------------

    def resolve_profession(self, identifier: str | None) -> ProfessionRecord | None:
        if not identifier:
            return None
        if identifier in self.professions:
            return self.professions[identifier]
        lowered = identifier.strip().lower()
        for prof in self.professions.values():
            if prof.name.lower() == lowered or prof.id.lower() == lowered:
                return prof
        return None

    def resolve_topic(self, identifier: str | None) -> TopicRecord | None:
        if not identifier:
            return None
        if identifier in self.topics:
            return self.topics[identifier]
        lowered = identifier.strip().lower()
        for topic in self.topics.values():
            if topic.name.lower() == lowered or topic.id.lower() == lowered:
                return topic
        return None

    def get_subtopic_ids(self, root_topic_id: str) -> list[str]:
        """Traverse IS_A hierarchy downwards from root_topic_id (including root)."""
        result = [root_topic_id]
        queue = deque([root_topic_id])
        while queue:
            cur = queue.popleft()
            for tid, rec in sorted(self.topics.items()):
                if rec.parent_topic_id == cur and tid not in result:
                    result.append(tid)
                    queue.append(tid)
        return result

    def get_transitive_prereqs(self, course_code: str) -> list[str]:
        """Return all transitive prerequisites ordered topologically."""
        needed: set[str] = set()
        stack = list(self.prereq_parents.get(course_code, []))
        while stack:
            p = stack.pop()
            if p not in needed:
                needed.add(p)
                stack.extend(self.prereq_parents.get(p, []))
        return sorted(needed, key=lambda c: (self.courses[c].earliest_semester, self.courses[c].default_semester, c))

    def get_downstream_chains(self, failed_code: str) -> list[list[str]]:
        """BFS shortest causal prerequisite chains from failed_code to every downstream course."""
        chains: dict[str, list[str]] = {}
        queue = deque([[failed_code]])
        while queue:
            path = queue.popleft()
            last = path[-1]
            for nxt in self.prereq_children.get(last, []):
                if nxt not in chains and nxt not in path:
                    new_path = [*path, nxt]
                    chains[nxt] = new_path
                    queue.append(new_path)
        return sorted(chains.values(), key=lambda p: (len(p), p[-1]))

    def build_topic_tree(self) -> list[TopicNode]:
        course_counts: dict[str, int] = defaultdict(int)
        for c in self.courses.values():
            for tid in c.topics:
                course_counts[tid] += 1
        skill_counts: dict[str, int] = defaultdict(int)
        for s in self.skills.values():
            if s.topic_id:
                skill_counts[s.topic_id] += 1

        nodes = {
            tid: TopicNode(
                id=t.id,
                name=t.name,
                parent_topic_id=t.parent_topic_id,
                skill_count=skill_counts[tid],
                course_count=course_counts[tid],
            )
            for tid, t in sorted(self.topics.items())
        }
        roots: list[TopicNode] = []
        for tid, node in nodes.items():
            if node.parent_topic_id and node.parent_topic_id in nodes:
                nodes[node.parent_topic_id].children.append(node)
            else:
                roots.append(node)
        return roots

    def to_catalog_response(self) -> CatalogResponse:
        courses = [
            CourseCatalogItem(
                code=c.code,
                name=c.name,
                credits=c.credits,
                default_semester=c.default_semester,
                category=c.category,
                offered_term=c.offered_term,
                prerequisites=list(c.prerequisites),
                prereq_expr=c.prereq_expr,
                topics=list(c.topics),
                skills=list(c.skills),
                earliest_semester=c.earliest_semester,
                downstream_count=c.downstream_count,
                is_bottleneck=c.is_bottleneck,
                source=c.source,
            )
            for c in sorted(self.courses.values(), key=lambda x: (x.default_semester, x.code))
        ]

        skills = [
            SkillCatalogItem(
                id=s.id,
                name=s.name,
                display_name=s.display_name,
                esco_uri=s.esco_uri,
                topic_id=s.topic_id,
                source=s.source,
            )
            for s in sorted(self.skills.values(), key=lambda x: x.id)
        ]

        professions: list[ProfessionCatalogItem] = []
        for p in sorted(self.professions.values(), key=lambda x: x.id):
            reqs = [
                ProfessionSkillRequirement(
                    skill_id=e.skill_id,
                    skill_name=self.skills[e.skill_id].name,
                    display_name=self.skills[e.skill_id].display_name,
                    importance=e.importance,
                    esco_weight=e.esco_weight,
                    job_freq_count=e.job_freq_count,
                    combined_weight=e.combined_weight,
                    source=e.source,
                )
                for e in sorted(
                    self.required_by_profession[p.id],
                    key=lambda x: (-x.combined_weight, x.skill_id),
                )
            ]
            professions.append(
                ProfessionCatalogItem(
                    id=p.id,
                    name=p.name,
                    esco_code=p.esco_code,
                    source=p.source,
                    required_skills=reqs,
                )
            )

        return CatalogResponse(
            courses=courses,
            skills=skills,
            professions=professions,
            topics=self.build_topic_tree(),
            presets=self.presets,
        )

    def graph_stats(self) -> dict[str, int]:
        return {
            "courses": len(self.courses),
            "prerequisites": sum(len(v) for v in self.prereq_parents.values()),
            "skills": len(self.skills),
            "professions": len(self.professions),
            "topics": len(self.topics),
            "teaches_skill_edges": len(self.teaches),
            "required_for_edges": len(self.required_for),
            "seed_presets": len(self.presets),
            "prerequisite_cycles": 1 if self.has_cycles else 0,
        }

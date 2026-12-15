"""Shared Pydantic v2 JSON API contract (Bara <-> Adrian boundary).

Locked against PRD Section 6, 7, and 8.2-8.3 so both MockReasoningProvider
and LiveReasoningProvider emit identical contract-compliant responses.
"""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field

Grade = Literal["A", "AB", "B", "BC", "C", "D", "E"]
OfferedTerm = Literal["odd", "even", "both"]
CourseCategory = Literal["core", "elective"]
SkillLevel = Literal["introduced", "practised", "mastered"]
Importance = Literal["essential", "optional"]
Religion = Literal["islam", "kristen", "katolik", "hindu", "buddha", "khonghucu"]

# Six mutually-exclusive Religion (MK Agama) courses kept in the catalog; the
# planner schedules only the student's selected religion (or none if another
# religion course was already passed/in progress).
RELIGION_COURSE_BY_KEY: dict[str, str] = {
    "islam": "UG234901",
    "kristen": "UG234902",
    "katolik": "UG234903",
    "hindu": "UG234904",
    "buddha": "UG234905",
    "khonghucu": "UG234906",
}
RELIGION_COURSES: frozenset[str] = frozenset(RELIGION_COURSE_BY_KEY.values())

GRADE_RANK: dict[str, int] = {
    "A": 40,
    "AB": 35,
    "B": 30,
    "BC": 25,
    "C": 20,
    "D": 10,
    "E": 0,
}

SKILL_LEVEL_WEIGHT: dict[str, float] = {
    "mastered": 1.0,
    "practised": 0.75,
    "introduced": 0.5,
}


# ---------------------------------------------------------------------------
# Health & Catalog Models
# ---------------------------------------------------------------------------


class ComponentStatus(BaseModel):
    status: Literal["ok", "mock", "unavailable", "fallback"]
    detail: str = ""


class HealthResponse(BaseModel):
    status: Literal["ok", "degraded"]
    reasoning_mode: Literal["mock", "live"]
    components: dict[str, ComponentStatus]
    graph_stats: dict[str, int]


class CourseCatalogItem(BaseModel):
    code: str
    name: str
    credits: int
    default_semester: int
    category: CourseCategory
    offered_term: OfferedTerm
    prerequisites: list[str] = Field(default_factory=list)
    prereq_expr: str | None = None
    topics: list[str] = Field(default_factory=list)
    skills: list[str] = Field(default_factory=list)
    earliest_semester: int = 1
    downstream_count: int = 0
    is_bottleneck: bool = False
    source: str = "ITS Informatics Curriculum 2023"


class SkillCatalogItem(BaseModel):
    id: str
    name: str
    display_name: str
    esco_uri: str
    topic_id: str
    source: str = "ESCO v1.2.1"


class ProfessionSkillRequirement(BaseModel):
    skill_id: str
    skill_name: str
    display_name: str
    importance: Importance
    esco_weight: float
    job_freq_count: int
    combined_weight: float
    source: str


class ProfessionCatalogItem(BaseModel):
    id: str
    name: str
    esco_code: str
    source: str = "ESCO v1.2.1 & 10 ID Job Postings"
    required_skills: list[ProfessionSkillRequirement] = Field(default_factory=list)


class TopicNode(BaseModel):
    id: str
    name: str
    parent_topic_id: str | None = None
    children: list[TopicNode] = Field(default_factory=list)
    skill_count: int = 0
    course_count: int = 0


class TranscriptEntry(BaseModel):
    course_code: str
    grade: Grade = "B"
    semester: int | None = None
    status: Literal["PASSED", "FAILED", "IN_PROGRESS"] | None = None


class StudentPreset(BaseModel):
    id: str
    name: str
    description: str
    current_semester: int
    max_credits: int
    suggested_profession: str
    transcript: list[TranscriptEntry]


class CatalogResponse(BaseModel):
    courses: list[CourseCatalogItem]
    skills: list[SkillCatalogItem]
    professions: list[ProfessionCatalogItem]
    topics: list[TopicNode]
    presets: list[StudentPreset]


# ---------------------------------------------------------------------------
# Planning Request & Response Models
# ---------------------------------------------------------------------------


WorkloadStrategy = Literal["finish_fast", "balanced", "light_final_year"]


class UnavailableOffering(BaseModel):
    course_code: str
    semester: int = Field(ge=1, le=14)


class PlanOptions(BaseModel):
    skill_threshold: Grade = "B"
    pass_threshold: Grade = "C"
    enforce_term_parity: bool = True
    planner_engine: Literal["z3", "greedy", "mock"] = "z3"
    max_semester: int = Field(default=8, ge=4, le=14)
    retake_weak_courses: list[str] = Field(default_factory=list)
    # Extended real-world ITS planning variables
    secondary_profession: str | None = None
    unavailable_offerings: list[UnavailableOffering] = Field(default_factory=list)
    allow_final_year_coreq: bool = False
    min_total_sks: int | None = Field(default=None, ge=0, le=200)
    min_elective_sks: int | None = Field(default=None, ge=0, le=60)
    workload_strategy: WorkloadStrategy = "finish_fast"
    pinned_courses: list[str] = Field(default_factory=list)
    excluded_courses: list[str] = Field(default_factory=list)
    internship_semester: int | None = Field(default=None, ge=1, le=14)
    internship_sks_cap: int = Field(default=9, ge=0, le=24)
    max_heavy_courses_per_sem: int | None = Field(default=None, ge=1, le=8)


class PlanGenerateRequest(BaseModel):
    current_semester: int = Field(default=3, ge=0, le=8)
    transcript: list[TranscriptEntry] = Field(default_factory=list)
    target_profession: str | None = "PROF_DS"
    target_topic: str | None = None
    religion: Religion = "islam"
    semester_sks_caps: dict[int, int] = Field(default_factory=dict)
    default_max_sks: int = Field(default=24, ge=6, le=30)
    options: PlanOptions = Field(default_factory=PlanOptions)


class ProfessionSummary(BaseModel):
    id: str
    name: str
    esco_code: str


class TopicSummary(BaseModel):
    id: str
    name: str


class PlannedCourse(BaseModel):
    code: str
    name: str
    credits: int
    default_semester: int
    offered_term: OfferedTerm
    category: CourseCategory
    is_retake: bool = False
    is_recommended_elective: bool = False
    is_bottleneck: bool = False
    is_overflow: bool = False
    utility_score: float = 0.0
    closes_skills: list[str] = Field(default_factory=list)
    prerequisites: list[str] = Field(default_factory=list)
    downstream_count: int = 0
    reason_tag: str = ""


class PlannedSemester(BaseModel):
    semester: int
    term_parity: Literal["odd", "even"]
    term_label: str  # e.g., "Ganjil" / "Genap"
    sks_used: int
    sks_cap: int
    is_overflow: bool = False
    courses: list[PlannedCourse] = Field(default_factory=list)


class SkillPathEvidence(BaseModel):
    skill_id: str
    skill_name: str
    display_name: str
    teach_level: SkillLevel
    teach_source: str
    advisor_reviewed: bool = True
    profession_id: str | None = None
    profession_name: str | None = None
    importance: Importance | None = None
    combined_weight: float | None = None
    job_freq_count: int | None = None
    required_source: str | None = None


class PrereqChainStep(BaseModel):
    from_code: str
    from_name: str
    to_code: str
    to_name: str
    status: Literal["passed", "failed", "planned", "missing"]
    source: str


class CourseExplanation(BaseModel):
    course_code: str
    course_name: str
    summary: str
    role: Literal["core", "recommended_elective", "retake", "topic_elective"]
    utility_score: float = 0.0
    prereq_chain: list[PrereqChainStep] = Field(default_factory=list)
    skill_paths: list[SkillPathEvidence] = Field(default_factory=list)
    sources: list[str] = Field(default_factory=list)


class SkillStatusItem(BaseModel):
    skill_id: str
    skill_name: str
    display_name: str
    importance: Importance = "essential"
    combined_weight: float = 1.0
    esco_uri: str = ""
    via_course_code: str | None = None
    via_course_name: str | None = None
    grade: Grade | None = None
    candidate_courses: list[str] = Field(default_factory=list)


class SkillSummary(BaseModel):
    mastered: list[SkillStatusItem] = Field(default_factory=list)
    weak: list[SkillStatusItem] = Field(default_factory=list)
    missing: list[SkillStatusItem] = Field(default_factory=list)
    readiness_pct: float = 0.0
    essential_covered_pct: float = 0.0
    projected_readiness_pct: float = 0.0


class RemediationHint(BaseModel):
    action_type: Literal[
        "raise_sks_cap",
        "extend_horizon",
        "disable_term_parity",
        "enable_coreq_waiver",
    ]
    label: str
    description: str
    params: dict[str, Any] = Field(default_factory=dict)


class CoreqWarning(BaseModel):
    course_code: str
    course_name: str
    prereq_code: str
    prereq_name: str
    semester: int
    message: str


class CareerPivotCost(BaseModel):
    profession_id: str
    profession_name: str
    current_readiness_pct: float
    remaining_elective_sks: int
    matching_electives_taken: list[str] = Field(default_factory=list)


class MultiTrackAdvisory(BaseModel):
    detected: bool
    active_professions: list[str] = Field(default_factory=list)
    cross_track_electives_taken: list[str] = Field(default_factory=list)
    summary: str = ""
    pivot_costs: list[CareerPivotCost] = Field(default_factory=list)


class UnsatDiagnostics(BaseModel):
    is_infeasible: bool
    summary: str
    unsat_core_ids: list[str] = Field(default_factory=list)
    human_reasons: list[str] = Field(default_factory=list)
    unscheduled_courses: list[str] = Field(default_factory=list)
    remediation_hints: list[RemediationHint] = Field(default_factory=list)


class BlockedCourseInfo(BaseModel):
    failed_course_code: str
    failed_course_name: str
    blocked_course_code: str
    blocked_course_name: str
    chain_depth: int
    dependency_chain: list[str]
    dependency_chain_names: list[str]
    mode: Literal["fail", "skip"] = "fail"


class ReasoningTrace(BaseModel):
    provider: str
    engine_used: str
    solve_time_ms: float
    prolog_derivations: list[str] = Field(default_factory=list)
    sympy_cnf_clauses: list[str] = Field(default_factory=list)
    cypher_queries: list[str] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)


class PlanGenerateResponse(BaseModel):
    status: Literal["optimal", "infeasible", "extended"]
    current_semester: int
    target_profession: ProfessionSummary | None = None
    secondary_profession: ProfessionSummary | None = None
    target_topic: TopicSummary | None = None
    semesters: list[PlannedSemester] = Field(default_factory=list)
    explanations: dict[str, CourseExplanation] = Field(default_factory=dict)
    skill_summary: SkillSummary
    blocked_courses: list[BlockedCourseInfo] = Field(default_factory=list)
    coreq_warnings: list[CoreqWarning] = Field(default_factory=list)
    multi_track_advisory: MultiTrackAdvisory | None = None
    unsat_diagnostics: UnsatDiagnostics | None = None
    extended_plan: list[PlannedSemester] | None = None
    reasoning_trace: ReasoningTrace


# ---------------------------------------------------------------------------
# What-If Simulation Models
# ---------------------------------------------------------------------------


class SimulatedFailure(BaseModel):
    course_code: str
    mode: Literal["fail", "skip", "unavailable"] = "fail"
    semester: int | None = None


class WhatIfRequest(PlanGenerateRequest):
    simulated_failures: list[SimulatedFailure] = Field(default_factory=list)
    ips_sks_penalty: int = Field(default=0, ge=0, le=12)
    next_semester_sks_cap_override: int | None = Field(default=None, ge=6, le=24)


class CourseSemesterDiff(BaseModel):
    course_code: str
    course_name: str
    baseline_semester: int | None
    revised_semester: int | None
    delta_semesters: int | None
    change_type: Literal["delayed", "retake_added", "moved_earlier", "dropped", "added", "unchanged"]


class WhatIfResponse(BaseModel):
    baseline_status: Literal["optimal", "infeasible", "extended"]
    revised_status: Literal["optimal", "infeasible", "extended"]
    simulated_failures: list[SimulatedFailure]
    blocked_courses: list[BlockedCourseInfo] = Field(default_factory=list)
    baseline_graduation_semester: int
    revised_graduation_semester: int
    graduation_delay_semesters: int
    next_semester_cap_before: int | None = None
    next_semester_cap_after: int | None = None
    coreq_warnings: list[CoreqWarning] = Field(default_factory=list)
    baseline_vs_revised_diff: list[CourseSemesterDiff] = Field(default_factory=list)
    baseline_plan: list[PlannedSemester] = Field(default_factory=list)
    revised_plan: list[PlannedSemester] = Field(default_factory=list)
    unsat_diagnostics: UnsatDiagnostics | None = None
    reasoning_trace: ReasoningTrace


# ---------------------------------------------------------------------------
# Readiness Comparison Models
# ---------------------------------------------------------------------------


class ReadinessCompareRequest(BaseModel):
    transcript: list[TranscriptEntry] = Field(default_factory=list)
    current_semester: int = Field(default=3, ge=0, le=8)
    skill_threshold: Grade = "B"
    pass_threshold: Grade = "C"


class ProfessionReadinessCard(BaseModel):
    profession_id: str
    profession_name: str
    esco_code: str
    readiness_pct: float
    essential_covered_pct: float
    mastered_skills: list[SkillStatusItem] = Field(default_factory=list)
    weak_skills: list[SkillStatusItem] = Field(default_factory=list)
    missing_skills: list[SkillStatusItem] = Field(default_factory=list)
    recommended_electives: list[CourseCatalogItem] = Field(default_factory=list)
    unique_electives: list[str] = Field(default_factory=list)


class PairwiseCourseDiff(BaseModel):
    profession_a_id: str
    profession_a_name: str
    profession_b_id: str
    profession_b_name: str
    only_in_a: list[str]
    only_in_b: list[str]
    symmetric_diff_count: int
    meets_target: bool


class ReadinessCompareResponse(BaseModel):
    professions: list[ProfessionReadinessCard]
    pairwise_course_diff_matrix: list[PairwiseCourseDiff]


# ---------------------------------------------------------------------------
# Topic Exploration & Course Graph Subgraph Models
# ---------------------------------------------------------------------------


class TopicSkillDetail(BaseModel):
    id: str
    name: str
    display_name: str
    esco_uri: str
    topic_id: str
    status: Literal["mastered", "weak", "missing", "unassessed"] = "unassessed"
    professions: list[str] = Field(default_factory=list)


class TopicCourseDetail(BaseModel):
    code: str
    name: str
    credits: int
    default_semester: int
    offered_term: OfferedTerm
    category: CourseCategory
    prerequisite_depth: int
    prerequisites: list[str] = Field(default_factory=list)
    teaches_skills: list[str] = Field(default_factory=list)
    student_status: Literal["passed", "weak", "failed", "eligible", "locked"] = "locked"


class TopicExploreRequest(BaseModel):
    transcript: list[TranscriptEntry] = Field(default_factory=list)
    skill_threshold: Grade = "B"
    pass_threshold: Grade = "C"


class TopicExploreResponse(BaseModel):
    topic: TopicNode
    subtopics: list[TopicNode] = Field(default_factory=list)
    skills: list[TopicSkillDetail] = Field(default_factory=list)
    courses: list[TopicCourseDetail] = Field(default_factory=list)


class GraphNode(BaseModel):
    id: str
    label: str
    node_type: Literal["course", "target_course", "prereq", "skill", "profession", "topic"]
    metadata: dict[str, Any] = Field(default_factory=dict)


class GraphEdge(BaseModel):
    id: str
    source: str
    target: str
    relation: Literal["PREREQUISITE_OF", "TEACHES_SKILL", "REQUIRED_FOR", "COVERS", "PART_OF"]
    label: str
    provenance: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class CourseGraphResponse(BaseModel):
    course_code: str
    course_name: str
    profession_id: str | None = None
    nodes: list[GraphNode] = Field(default_factory=list)
    edges: list[GraphEdge] = Field(default_factory=list)
    summary: str = ""

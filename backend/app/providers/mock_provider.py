"""Deterministic, constraint-valid MockReasoningProvider over real `import/*.csv`.

Used during parallel Layer 3 development (Weeks 12-14) and as a fallback/reference
implementation obeying the exact same `ReasoningProvider` protocol and Pydantic
schemas as Bara's Layer 2 `LiveReasoningProvider`.
"""

from __future__ import annotations

import time
from collections import defaultdict

from app.models.schemas import (
    GRADE_RANK,
    RELIGION_COURSE_BY_KEY,
    RELIGION_COURSES,
    SKILL_LEVEL_WEIGHT,
    BlockedCourseInfo,
    CourseCatalogItem,
    CourseExplanation,
    CourseGraphResponse,
    CourseSemesterDiff,
    Grade,
    GraphEdge,
    GraphNode,
    PairwiseCourseDiff,
    PlanGenerateRequest,
    PlanGenerateResponse,
    PlannedCourse,
    PlannedSemester,
    PrereqChainStep,
    ProfessionReadinessCard,
    ProfessionSummary,
    ReadinessCompareRequest,
    ReadinessCompareResponse,
    ReasoningTrace,
    RemediationHint,
    SimulatedFailure,
    SkillPathEvidence,
    SkillStatusItem,
    SkillSummary,
    TopicCourseDetail,
    TopicExploreResponse,
    TopicNode,
    TopicSkillDetail,
    TopicSummary,
    TranscriptEntry,
    UnsatDiagnostics,
    WhatIfRequest,
    WhatIfResponse,
)
from app.repositories.catalog import CatalogRepository, CourseRecord


def _term_parity(semester: int) -> tuple[str, str]:
    if semester % 2 == 1:
        return "odd", "Ganjil"
    return "even", "Genap"


def _matches_term(course: CourseRecord, semester: int, enforce_term_parity: bool) -> bool:
    if not enforce_term_parity or course.offered_term == "both":
        return True
    parity, _ = _term_parity(semester)
    return course.offered_term == parity


class MockReasoningProvider:
    """Layer 3 parallel-track reasoning provider operating on real ITS CSV data."""

    mode: str = "mock"

    def __init__(self, catalog: CatalogRepository) -> None:
        self.catalog = catalog

    # -----------------------------------------------------------------------
    # Transcript Evaluation (mirrors SWI-Prolog rules.pl dual grade semantics)
    # -----------------------------------------------------------------------

    def _classify_transcript(
        self,
        transcript: list[TranscriptEntry],
        pass_threshold: Grade,
        skill_threshold: Grade,
        retake_weak_courses: list[str] | None = None,
    ) -> tuple[dict[str, Grade], dict[str, Grade], dict[str, Grade], set[str]]:
        """Return (passed_all, mastered_courses, weak_courses, failed_courses).

        If a student has multiple entries for the same course, keep the highest grade.
        """
        best_grade: dict[str, tuple[int, Grade, str | None]] = {}
        for entry in transcript:
            if entry.course_code not in self.catalog.courses:
                continue
            rank = GRADE_RANK[entry.grade]
            prev = best_grade.get(entry.course_code)
            if prev is None or rank > prev[0]:
                best_grade[entry.course_code] = (rank, entry.grade, entry.status)

        pass_min = GRADE_RANK[pass_threshold]
        skill_min = GRADE_RANK[skill_threshold]
        forced_retakes = set(retake_weak_courses or [])

        passed_all: dict[str, Grade] = {}
        mastered_courses: dict[str, Grade] = {}
        weak_courses: dict[str, Grade] = {}
        failed_courses: set[str] = set()

        for code, (rank, grade, explicit_status) in sorted(best_grade.items()):
            is_failed = explicit_status == "FAILED" or rank < pass_min
            if is_failed:
                failed_courses.add(code)
            else:
                passed_all[code] = grade
                if rank >= skill_min:
                    mastered_courses[code] = grade
                else:
                    weak_courses[code] = grade

        # Optional user-requested retake of weak courses
        for code in forced_retakes:
            if code in weak_courses:
                passed_all.pop(code, None)

        return passed_all, mastered_courses, weak_courses, failed_courses

    def _infer_skills(
        self,
        mastered_courses: dict[str, Grade],
        weak_courses: dict[str, Grade],
    ) -> tuple[dict[str, tuple[str, Grade]], dict[str, tuple[str, Grade]]]:
        """Derive has_skill and weak_skill maps: skill_id -> (course_code, grade)."""
        has_skill: dict[str, tuple[str, Grade]] = {}
        weak_skill: dict[str, tuple[str, Grade]] = {}

        for code, grade in sorted(mastered_courses.items()):
            for edge in self.catalog.teaches_by_course.get(code, []):
                prev = has_skill.get(edge.skill_id)
                if prev is None or GRADE_RANK[grade] > GRADE_RANK[prev[1]]:
                    has_skill[edge.skill_id] = (code, grade)

        for code, grade in sorted(weak_courses.items()):
            for edge in self.catalog.teaches_by_course.get(code, []):
                if edge.skill_id not in has_skill:
                    prev = weak_skill.get(edge.skill_id)
                    if prev is None or GRADE_RANK[grade] > GRADE_RANK[prev[1]]:
                        weak_skill[edge.skill_id] = (code, grade)

        return has_skill, weak_skill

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
            skill_specs = [
                (e.skill_id, e.importance, e.combined_weight) for e in req_edges
            ]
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
                if sid in planned_skills:
                    projected_weight += weight
                else:
                    projected_weight += weight * 0.5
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

    def _compute_elective_utilities(
        self,
        profession_id: str | None,
        topic_id: str | None,
        has_skill: dict[str, tuple[str, Grade]],
        passed_all: dict[str, Grade],
    ) -> dict[str, tuple[float, list[str]]]:
        """Compute utility(C, J, S) per PRD Section 6.3 for every candidate elective."""
        utilities: dict[str, tuple[float, list[str]]] = {}

        if profession_id:
            req_map = {
                e.skill_id: e for e in self.catalog.required_by_profession.get(profession_id, [])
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
                        # Career specialization reinforcement for mastered skills
                        score += round(0.25 * req.combined_weight * lvl_w, 4)
                        closed.append(t_edge.skill_id)
                if score > 0:
                    utilities[code] = (round(score, 4), sorted(set(closed)))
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

    # -----------------------------------------------------------------------
    # Constraint-Valid Semester Packer (Topological + Term Parity + SKS Caps)
    # -----------------------------------------------------------------------

    def _pack_courses(
        self,
        required_codes: set[str],
        elective_utilities: dict[str, tuple[float, list[str]]],
        passed_all: dict[str, Grade],
        failed_courses: set[str],
        current_semester: int,
        max_semester: int,
        semester_sks_caps: dict[int, int],
        default_max_sks: int,
        enforce_term_parity: bool,
        min_semester_override: dict[str, int] | None = None,
    ) -> tuple[list[PlannedSemester], list[str], dict[str, int]]:
        """Schedule courses into semesters (current_semester+1 .. max_semester).

        Guarantees zero prerequisite ordering violations, zero term-parity violations,
        and zero SKS cap overflows.
        """
        min_override = min_semester_override or {}
        start_sem = max(1, current_semester + 1)

        # Ensure all transitive prerequisites of required_codes are included if unpassed
        to_schedule: set[str] = set()
        stack = list(required_codes)
        while stack:
            c = stack.pop()
            if c in passed_all or c in to_schedule:
                continue
            to_schedule.add(c)
            for pre in self.catalog.prereq_parents.get(c, []):
                if pre not in passed_all and pre not in to_schedule:
                    stack.append(pre)

        # Determine priority order: retakes & bottleneck core courses first, then career electives
        def sort_key(code: str) -> tuple[int, int, int, float, str]:
            c = self.catalog.courses[code]
            is_retake = 0 if code in failed_courses else 1
            is_core = 0 if c.category == "core" else 1
            util = elective_utilities.get(code, (0.0, []))[0]
            # Higher downstream impact scheduled earlier to avoid late-semester cascade crunches
            return (
                is_retake,
                is_core,
                c.default_semester,
                -(c.downstream_count * 0.1 + util),
                code,
            )

        completed_sem: dict[str, int] = {code: 0 for code in passed_all}
        scheduled_sem: dict[str, int] = {}
        semesters: list[PlannedSemester] = []
        remaining = set(to_schedule)

        for sem in range(start_sem, max_semester + 1):
            parity, term_label = _term_parity(sem)
            cap = semester_sks_caps.get(sem, default_max_sks)
            used = 0
            sem_courses: list[PlannedCourse] = []

            # Eligible in this semester: all prereqs completed in strictly earlier semester
            eligible = []
            for code in remaining:
                course = self.catalog.courses[code]
                if not _matches_term(course, sem, enforce_term_parity):
                    continue
                if sem < course.earliest_semester:
                    continue
                if sem < min_override.get(code, 1):
                    continue
                prereqs = self.catalog.prereq_parents.get(code, [])
                if all(p in completed_sem and completed_sem[p] < sem for p in prereqs):
                    eligible.append(code)

            eligible.sort(key=sort_key)

            for code in eligible:
                course = self.catalog.courses[code]
                if used + course.credits > cap:
                    continue
                used += course.credits
                scheduled_sem[code] = sem
                remaining.remove(code)
                util, closed = elective_utilities.get(code, (0.0, []))
                is_retake = code in failed_courses
                is_rec_elec = course.category == "elective" and code in elective_utilities

                if is_retake:
                    reason_tag = "Retake required (failed)"
                elif is_rec_elec:
                    reason_tag = "Career-aligned elective"
                elif course.is_bottleneck:
                    reason_tag = f"Core bottleneck ({course.downstream_count} downstream)"
                else:
                    reason_tag = "Curriculum core"

                sem_courses.append(
                    PlannedCourse(
                        code=course.code,
                        name=course.name,
                        credits=course.credits,
                        default_semester=course.default_semester,
                        offered_term=course.offered_term,
                        category=course.category,
                        is_retake=is_retake,
                        is_recommended_elective=is_rec_elec,
                        is_bottleneck=course.is_bottleneck,
                        is_overflow=False,
                        utility_score=util,
                        closes_skills=closed,
                        prerequisites=list(course.prerequisites),
                        downstream_count=course.downstream_count,
                        reason_tag=reason_tag,
                    )
                )

            # Commit completed courses AFTER packing the semester so same-semester prereq chains are impossible
            for pc in sem_courses:
                completed_sem[pc.code] = sem

            semesters.append(
                PlannedSemester(
                    semester=sem,
                    term_parity=parity,  # type: ignore[arg-type]
                    term_label=term_label,
                    sks_used=used,
                    sks_cap=cap,
                    is_overflow=False,
                    courses=sem_courses,
                )
            )

        unscheduled = sorted(remaining, key=sort_key)
        return semesters, unscheduled, scheduled_sem

    # -----------------------------------------------------------------------
    # Explanations & Provenance Builders (E4: 100% non-empty path & sources)
    # -----------------------------------------------------------------------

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

            # Prerequisite chain (direct + transitive edges leading to this course)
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

            # Skill -> Profession provenance paths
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

            # Detect if any prerequisite ancestor was failed (Slide 14 "Why waits?" explanation)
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
            for chain in self.catalog.get_downstream_chains(f_code):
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
        unscheduled: list[str],
        semesters: list[PlannedSemester],
        max_semester: int,
        enforce_term_parity: bool,
        failed_courses: set[str],
    ) -> UnsatDiagnostics:
        unsat_ids: list[str] = []
        reasons: list[str] = []
        hints: list[RemediationHint] = []

        saturated_sems = [s for s in semesters if s.sks_cap - s.sks_used < 3]
        for s in saturated_sems[:3]:
            unsat_ids.append(f"cap_sem_{s.semester}")

        if saturated_sems:
            sem_list = ", ".join(f"Sem {s.semester} ({s.sks_used}/{s.sks_cap} SKS)" for s in saturated_sems[:3])
            reasons.append(f"Credit limit saturation in {sem_list} prevents packing remaining courses by Sem {max_semester}.")
            suggested_caps = {s.semester: min(24, s.sks_cap + 4) for s in saturated_sems}
            hints.append(
                RemediationHint(
                    action_type="raise_sks_cap",
                    label="Raise SKS Cap (+4 SKS on tight semesters)",
                    description=f"Increase credit caps on {', '.join(f'Sem {k}' for k in suggested_caps)} up to 24 SKS.",
                    params={"semester_sks_caps": suggested_caps},
                )
            )

        for code in unscheduled[:4]:
            c = self.catalog.courses[code]
            unsat_ids.append(f"term_{code}")
            if c.prerequisites:
                unsat_ids.append(f"prereq_{code}_{c.prerequisites[0]}")

        if failed_courses:
            f_names = ", ".join(f"{c} ({self.catalog.courses[c].name})" for c in sorted(failed_courses)[:3])
            reasons.append(
                f"Retaking failed course(s) {f_names} shifts downstream prerequisite chains beyond Semester {max_semester}."
            )

        if enforce_term_parity:
            reasons.append(
                f"Odd/Even (Ganjil/Genap) course offering parity delays retakes and dependent courses until the next matching term."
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
                description=f"Accept the extended {max_semester + 2}-semester study plan preview shown in amber.",
                params={"max_semester": max_semester + 2},
            ),
        )

        unsched_labels = ", ".join(f"{c} ({self.catalog.courses[c].name})" for c in unscheduled[:4])
        if len(unscheduled) > 4:
            unsched_labels += f" +{len(unscheduled) - 4} more"

        return UnsatDiagnostics(
            is_infeasible=True,
            summary=f"{len(unscheduled)} course(s) could not fit within Semester {max_semester}: {unsched_labels}.",
            unsat_core_ids=list(dict.fromkeys(unsat_ids)),
            human_reasons=reasons,
            unscheduled_courses=unscheduled,
            remediation_hints=hints,
        )

    # -----------------------------------------------------------------------
    # Public Protocol Methods
    # -----------------------------------------------------------------------

    def generate_plan(
        self,
        req: PlanGenerateRequest,
        min_semester_override: dict[str, int] | None = None,
        excluded_electives: set[str] | None = None,
    ) -> PlanGenerateResponse:
        t0 = time.perf_counter()

        prof = self.catalog.resolve_profession(req.target_profession)
        topic = self.catalog.resolve_topic(req.target_topic) if not prof else None

        passed_all, mastered_courses, weak_courses, failed_courses = self._classify_transcript(
            req.transcript,
            req.options.pass_threshold,
            req.options.skill_threshold,
            req.options.retake_weak_courses,
        )
        has_skill, weak_skill = self._infer_skills(mastered_courses, weak_courses)

        elective_utilities = self._compute_elective_utilities(
            prof.id if prof else None,
            topic.id if topic else None,
            has_skill,
            passed_all,
        )
        if excluded_electives:
            for code in excluded_electives:
                elective_utilities.pop(code, None)

        # Mutually-exclusive MK Agama: schedule only the selected religion unless
        # any religion course is already passed/in progress.
        selected_religion = RELIGION_COURSE_BY_KEY[req.religion]
        religion_satisfied = any(code in passed_all for code in RELIGION_COURSES)

        # Required set: all unpassed non-religion core courses + failed courses
        # + the selected MK Agama + top career/topic electives
        required_codes: set[str] = {
            c.code
            for c in self.catalog.courses.values()
            if c.category == "core"
            and c.code not in passed_all
            and c.code not in RELIGION_COURSES
        }
        required_codes |= {c for c in failed_courses if c not in RELIGION_COURSES}
        if not religion_satisfied:
            required_codes.add(selected_religion)
        # Select career/topic electives (top 6 by utility so plans remain realistic yet differentiated)
        top_electives = [
            code
            for code, _ in sorted(
                elective_utilities.items(),
                key=lambda kv: (-kv[1][0], self.catalog.courses[kv[0]].default_semester, kv[0]),
            )[:6]
        ]
        required_codes |= set(top_electives)

        semesters, unscheduled, scheduled_sem = self._pack_courses(
            required_codes=required_codes,
            elective_utilities=elective_utilities,
            passed_all=passed_all,
            failed_courses=failed_courses,
            current_semester=req.current_semester,
            max_semester=req.options.max_semester,
            semester_sks_caps=req.semester_sks_caps,
            default_max_sks=req.default_max_sks,
            enforce_term_parity=req.options.enforce_term_parity,
            min_semester_override=min_semester_override,
        )

        extended_plan: list[PlannedSemester] | None = None
        unsat_diag: UnsatDiagnostics | None = None
        status: str = "optimal"

        if unscheduled:
            unsat_diag = self._build_unsat_diagnostics(
                unscheduled=unscheduled,
                semesters=semesters,
                max_semester=req.options.max_semester,
                enforce_term_parity=req.options.enforce_term_parity,
                failed_courses=failed_courses,
            )
            # Compute extended horizon preview up to max(12, max_semester + 4)
            ext_max = max(12, req.options.max_semester + 4)
            ext_sems, ext_unsched, ext_sched_map = self._pack_courses(
                required_codes=required_codes,
                elective_utilities=elective_utilities,
                passed_all=passed_all,
                failed_courses=failed_courses,
                current_semester=req.current_semester,
                max_semester=ext_max,
                semester_sks_caps=req.semester_sks_caps,
                default_max_sks=req.default_max_sks,
                enforce_term_parity=req.options.enforce_term_parity,
                min_semester_override=min_semester_override,
            )
            # Trim trailing empty overflow semesters
            while ext_sems and ext_sems[-1].semester > req.options.max_semester and not ext_sems[-1].courses:
                ext_sems.pop()
            for s in ext_sems:
                if s.semester > req.options.max_semester:
                    s.is_overflow = True
                    for pc in s.courses:
                        pc.is_overflow = True

            extended_plan = ext_sems
            scheduled_for_explanations = ext_sched_map
            status = "extended" if not ext_unsched else "infeasible"
        else:
            scheduled_for_explanations = scheduled_sem

        explanations = self._build_explanations(
            scheduled_sem=scheduled_for_explanations,
            elective_utilities=elective_utilities,
            passed_all=passed_all,
            failed_courses=failed_courses,
            profession_id=prof.id if prof else None,
        )

        skill_summary = self._build_skill_summary(
            profession_id=prof.id if prof else None,
            topic_id=topic.id if topic else None,
            has_skill=has_skill,
            weak_skill=weak_skill,
            passed_all=passed_all,
            planned_codes=set(scheduled_for_explanations.keys()),
        )

        blocked_courses = self._build_blocked_info(failed_courses)

        elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        prolog_trace = [
            f"has_skill(student, '{sid}', '{req.options.skill_threshold}') :- passed(student, '{c}', '{g}'), teaches('{c}', '{sid}', _)."
            for sid, (c, g) in sorted(has_skill.items())[:8]
        ]
        for sid, (c, g) in sorted(weak_skill.items())[:4]:
            prolog_trace.append(
                f"weak_skill(student, '{sid}', '{c}', '{g}') :- pass_ok('{g}', '{req.options.pass_threshold}'), \\+ grade_ok('{g}', '{req.options.skill_threshold}')."
            )
        for bc in blocked_courses[:5]:
            prolog_trace.append(
                f"blocked(student, '{bc.failed_course_code}', '{bc.blocked_course_code}') :- failed(student, '{bc.failed_course_code}'), prereq_plus('{bc.failed_course_code}', '{bc.blocked_course_code}')."
            )

        cnf_trace = [
            f"CNF({code}): {' & '.join(self.catalog.prereq_parents[code])}"
            for code in sorted(scheduled_for_explanations.keys())
            if self.catalog.prereq_parents.get(code)
        ][:10]

        cypher_trace = [
            f"MATCH (j:Profession {{id: '{prof.id}'}})<-[:REQUIRED_FOR]-(k:Skill)<-[:TEACHES_SKILL]-(c:Course) RETURN c.code, k.id"
            if prof
            else f"MATCH (c:Course)-[:COVERS]->(t:Topic {{id: '{topic.id if topic else 'ALL'}'}}) RETURN c.code, t.id",
            "MATCH path = (root:Course)-[:PREREQUISITE_OF*0..]->(c:Course) WHERE NOT ()-[:PREREQUISITE_OF]->(root) RETURN c.code, max(length(path)) + 1 AS earliest_sem",
        ]

        trace = ReasoningTrace(
            provider="MockReasoningProvider (CSV Graph Engine — Ready for Live Swap)",
            engine_used=f"{req.options.planner_engine}_compatible_topological_packer",
            solve_time_ms=elapsed_ms,
            prolog_derivations=prolog_trace,
            sympy_cnf_clauses=cnf_trace,
            cypher_queries=cypher_trace,
            notes=[
                f"Evaluated {len(self.catalog.courses)} ITS Informatics courses and {len(self.catalog.skills)} ESCO skills from import/*.csv.",
                f"Dual grade policy active: pass >= {req.options.pass_threshold}, skill mastery >= {req.options.skill_threshold}.",
                f"Term parity (Ganjil/Genap): {'ENFORCED' if req.options.enforce_term_parity else 'RELAXED'}.",
                (
                    "Religion requirement already satisfied by a passed religion course; no additional MK Agama scheduled."
                    if religion_satisfied
                    else f"Religion requirement: {selected_religion} ({req.religion}) is the only MK Agama scheduled."
                ),
            ],
        )

        return PlanGenerateResponse(
            status=status,  # type: ignore[arg-type]
            current_semester=req.current_semester,
            target_profession=(
                ProfessionSummary(id=prof.id, name=prof.name, esco_code=prof.esco_code)
                if prof
                else None
            ),
            target_topic=TopicSummary(id=topic.id, name=topic.name) if topic else None,
            semesters=semesters,
            explanations=explanations,
            skill_summary=skill_summary,
            blocked_courses=blocked_courses,
            unsat_diagnostics=unsat_diag,
            extended_plan=extended_plan,
            reasoning_trace=trace,
        )

    def simulate_what_if(self, req: WhatIfRequest) -> WhatIfResponse:
        t0 = time.perf_counter()

        # 1. Baseline plan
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

        # 2. Apply simulated failures / skips
        modified_transcript = [
            e for e in req.transcript
            if e.course_code not in {sf.course_code for sf in req.simulated_failures}
        ]
        min_override: dict[str, int] = {}
        excluded_electives: set[str] = set()
        sim_failed_set: set[str] = set()
        mode_map: dict[str, str] = {}

        for sf in req.simulated_failures:
            if sf.course_code not in self.catalog.courses:
                continue
            course = self.catalog.courses[sf.course_code]
            sim_failed_set.add(sf.course_code)
            mode_map[sf.course_code] = sf.mode

            if sf.course_code in baseline_map:
                # Simulated fail/skip of a FUTURE planned course at semester t0
                t0_sem = baseline_map[sf.course_code]
                if sf.mode == "skip" and course.category == "elective":
                    excluded_electives.add(sf.course_code)
                else:
                    # Push retake/deferral strictly after t0_sem
                    step = 2 if (req.options.enforce_term_parity and course.offered_term != "both") else 1
                    min_override[sf.course_code] = t0_sem + step
            else:
                # Simulated fail/skip of a PAST/CURRENT transcript course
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
                    # Skipped past course: removed from transcript; if elective, exclude
                    if course.category == "elective":
                        excluded_electives.add(sf.course_code)

        revised_req = PlanGenerateRequest(
            current_semester=req.current_semester,
            transcript=modified_transcript,
            target_profession=req.target_profession,
            target_topic=req.target_topic,
            religion=req.religion,
            semester_sks_caps=dict(req.semester_sks_caps),
            default_max_sks=req.default_max_sks,
            options=req.options,
        )
        revised_resp = self.generate_plan(
            revised_req,
            min_semester_override=min_override,
            excluded_electives=excluded_electives,
        )
        revised_active = revised_resp.extended_plan or revised_resp.semesters
        revised_map: dict[str, int] = {
            pc.code: s.semester for s in revised_active for pc in s.courses
        }

        # Mark simulated future-failed courses as retake in revised plan for visual clarity
        for s in revised_active:
            for pc in s.courses:
                if pc.code in sim_failed_set and mode_map.get(pc.code) == "fail":
                    pc.is_retake = True
                    pc.reason_tag = "Simulated retake"

        base_grad = max((s.semester for s in baseline_active if s.courses), default=req.current_semester)
        rev_grad = max((s.semester for s in revised_active if s.courses), default=req.current_semester)
        delay = max(0, rev_grad - base_grad)

        # Build Before vs. After diff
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

        trace = ReasoningTrace(
            provider="MockReasoningProvider (What-If Cascade Simulator)",
            engine_used=f"{req.options.planner_engine}_what_if_replan",
            solve_time_ms=elapsed_ms,
            prolog_derivations=[
                f"blocked(student, '{b.failed_course_code}', '{b.blocked_course_code}') [depth={b.chain_depth}]"
                for b in blocked[:10]
            ],
            sympy_cnf_clauses=revised_resp.reasoning_trace.sympy_cnf_clauses,
            cypher_queries=[
                f"MATCH (f:Course {{code: '{sf.course_code}'}})-[p:PREREQUISITE_OF*1..]->(d:Course) RETURN f.code, d.code, length(p)"
                for sf in req.simulated_failures
            ],
            notes=[
                f"Simulated {len(req.simulated_failures)} failure/skip event(s).",
                f"Detected {len(blocked)} downstream blocked course relation(s); graduation delay = +{delay} semester(s).",
            ],
        )

        return WhatIfResponse(
            baseline_status=baseline_resp.status,
            revised_status=revised_resp.status,
            simulated_failures=req.simulated_failures,
            blocked_courses=blocked,
            baseline_graduation_semester=base_grad,
            revised_graduation_semester=rev_grad,
            graduation_delay_semesters=delay,
            baseline_vs_revised_diff=diffs,
            baseline_plan=baseline_active,
            revised_plan=revised_active,
            unsat_diagnostics=revised_resp.unsat_diagnostics,
            reasoning_trace=trace,
        )

    def compare_readiness(self, req: ReadinessCompareRequest) -> ReadinessCompareResponse:
        passed_all, mastered_courses, weak_courses, _ = self._classify_transcript(
            req.transcript,
            req.pass_threshold,
            req.skill_threshold,
        )
        has_skill, weak_skill = self._infer_skills(mastered_courses, weak_courses)

        electives_by_prof: dict[str, list[str]] = {}
        cards: list[ProfessionReadinessCard] = []

        catalog_items = {c.code: c for c in self.catalog.to_catalog_response().courses}

        for prof in sorted(self.catalog.professions.values(), key=lambda p: p.id):
            utils = self._compute_elective_utilities(prof.id, None, has_skill, passed_all)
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
                has_skill=has_skill,
                weak_skill=weak_skill,
                passed_all=passed_all,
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

        # Pairwise symmetric difference matrix (E2 metric)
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

        passed_all, mastered_courses, weak_courses, failed_courses = self._classify_transcript(
            transcript or [],
            pass_threshold,
            skill_threshold,
        )
        has_skill, weak_skill = self._infer_skills(mastered_courses, weak_courses)
        has_transcript = bool(transcript)

        skills_out: list[TopicSkillDetail] = []
        for s in sorted(self.catalog.skills.values(), key=lambda x: x.id):
            if s.topic_id not in subtopic_set:
                continue
            if not has_transcript:
                st = "unassessed"
            elif s.id in has_skill:
                st = "mastered"
            elif s.id in weak_skill:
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

            if c.code in mastered_courses:
                c_status = "passed"
            elif c.code in weak_courses:
                c_status = "weak"
            elif c.code in failed_courses:
                c_status = "failed"
            elif all(p in passed_all for p in c.prerequisites):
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
        sub_nodes = [tree_nodes[tid] for tid in subtopic_ids if tid != topic_rec.id and tid in tree_nodes]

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

        # Target course node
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

        # Transitive prerequisite nodes & edges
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

        # Skills taught & linked professions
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

        # If course has no skills mapped yet, include its Topic nodes so the graph is always informative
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

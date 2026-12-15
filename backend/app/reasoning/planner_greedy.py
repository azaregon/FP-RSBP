"""Deterministic Greedy Topological Fallback Scheduler (Layer 2).

Supports all 10 extended academic variables: SymPy CNF prerequisite clauses,
odd/even term parity, per-semester SKS caps, unavailable offerings, final-year
co-requisite waiver with explicit warnings, total/elective SKS quotas, pinned
& excluded electives, heavy-course limits, and workload strategy.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from app.models.schemas import CoreqWarning, PlannedCourse, PlannedSemester, WorkloadStrategy
from app.reasoning.prereq_cnf import CourseCNF
from app.repositories.catalog import CatalogRepository, CourseRecord


def term_parity(semester: int) -> tuple[str, str]:
    if semester % 2 == 1:
        return "odd", "Ganjil"
    return "even", "Genap"


def matches_term(course: CourseRecord, semester: int, enforce_term_parity: bool) -> bool:
    if not enforce_term_parity or course.offered_term == "both":
        return True
    parity, _ = term_parity(semester)
    return course.offered_term == parity


def is_heavy_course(course: CourseRecord) -> bool:
    return course.credits >= 4 or course.is_bottleneck


@dataclass
class PlanningConstraints:
    unavailable_map: dict[str, set[int]] = field(default_factory=dict)
    allow_final_year_coreq: bool = False
    min_total_sks: int | None = None
    min_elective_sks: int | None = None
    workload_strategy: WorkloadStrategy = "finish_fast"
    pinned_courses: set[str] = field(default_factory=set)
    excluded_courses: set[str] = field(default_factory=set)
    max_heavy_courses_per_sem: int | None = None
    min_semester_override: dict[str, int] = field(default_factory=dict)


@dataclass
class ScheduleResult:
    engine_used: str
    feasible: bool
    semesters: list[PlannedSemester]
    scheduled_sem: dict[str, int]
    unscheduled: list[str]
    unsat_core_ids: list[str] = field(default_factory=list)
    coreq_warnings: list[CoreqWarning] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)


def detect_coreq_warnings(
    catalog: CatalogRepository,
    cnf_map: dict[str, CourseCNF],
    scheduled_sem: dict[str, int],
    passed_all: set[str],
) -> list[CoreqWarning]:
    """Identify any course placed in the same semester as an unpassed prerequisite."""
    warnings: list[CoreqWarning] = []
    seen: set[tuple[str, str]] = set()
    for code, sem in sorted(scheduled_sem.items()):
        cnf = cnf_map.get(code)
        clauses = cnf.clauses if cnf else [[p] for p in catalog.prereq_parents.get(code, [])]
        for or_clause in clauses:
            if any(p in passed_all for p in or_clause):
                continue
            if any(p in scheduled_sem and scheduled_sem[p] < sem for p in or_clause):
                continue
            for p in or_clause:
                if p in scheduled_sem and scheduled_sem[p] == sem and (code, p) not in seen:
                    seen.add((code, p))
                    c_rec = catalog.courses[code]
                    p_rec = catalog.courses[p]
                    warnings.append(
                        CoreqWarning(
                            course_code=code,
                            course_name=c_rec.name,
                            prereq_code=p,
                            prereq_name=p_rec.name,
                            semester=sem,
                            message=(
                                f"Requires academic advisor waiver: {code} ({c_rec.name}) is scheduled "
                                f"concurrently with prerequisite {p} ({p_rec.name}) in Semester {sem}."
                            ),
                        )
                    )
    return warnings


def expand_required_closure(
    catalog: CatalogRepository,
    cnf_map: dict[str, CourseCNF],
    target_codes: set[str],
    passed_all: set[str],
) -> set[str]:
    """Expand target courses to include all unpassed prerequisites needed to satisfy CNF."""
    closure: set[str] = set()
    stack = sorted(target_codes)
    while stack:
        code = stack.pop()
        if code in passed_all or code in closure or code not in catalog.courses:
            continue
        closure.add(code)
        cnf = cnf_map.get(code)
        clauses = cnf.clauses if cnf else [[p] for p in catalog.prereq_parents.get(code, [])]
        for or_clause in clauses:
            if any(p in passed_all for p in or_clause):
                continue
            if any(p in closure for p in or_clause):
                continue
            best = min(
                (p for p in or_clause if p in catalog.courses),
                key=lambda p: (
                    catalog.courses[p].earliest_semester,
                    catalog.courses[p].default_semester,
                    p,
                ),
                default=None,
            )
            if best and best not in passed_all and best not in closure:
                stack.append(best)
    return closure


def schedule_greedy(
    catalog: CatalogRepository,
    cnf_map: dict[str, CourseCNF],
    earliest_map: dict[str, int],
    mandatory_codes: set[str],
    elective_utilities: dict[str, tuple[float, list[str]]],
    passed_all: set[str],
    failed_courses: set[str],
    current_semester: int,
    max_semester: int,
    semester_sks_caps: dict[int, int],
    default_max_sks: int,
    enforce_term_parity: bool,
    min_semester_override: dict[str, int] | None = None,
    constraints: PlanningConstraints | None = None,
) -> ScheduleResult:
    """Pack courses via deterministic topological bin-packing obeying all constraints."""
    cfg = constraints or PlanningConstraints()
    min_override = dict(cfg.min_semester_override)
    if min_semester_override:
        min_override.update(min_semester_override)

    start_sem = max(1, current_semester + 1)

    filtered_utils = {
        code: val
        for code, val in elective_utilities.items()
        if code not in cfg.excluded_courses
    }

    top_electives = [
        code
        for code, _ in sorted(
            filtered_utils.items(),
            key=lambda kv: (-kv[1][0], catalog.courses[kv[0]].default_semester, kv[0]),
        )[:6]
    ]

    effective_mandatory = set(mandatory_codes) | {
        c
        for c in cfg.pinned_courses
        if c in catalog.courses and c not in passed_all and c not in cfg.excluded_courses
    }
    target_set = set(effective_mandatory) | set(top_electives)
    to_schedule = expand_required_closure(catalog, cnf_map, target_set, passed_all)

    # Expand with extra available electives if min_total_sks or min_elective_sks requires more SKS
    earned_sks = sum(catalog.courses[c].credits for c in passed_all if c in catalog.courses)
    earned_elec_sks = sum(
        catalog.courses[c].credits
        for c in passed_all
        if c in catalog.courses and catalog.courses[c].category == "elective"
    )
    extra_electives = [
        c.code
        for c in sorted(
            catalog.courses.values(),
            key=lambda x: (
                -filtered_utils.get(x.code, (0.0, []))[0],
                x.default_semester,
                x.code,
            ),
        )
        if c.category == "elective"
        and c.code not in passed_all
        and c.code not in to_schedule
        and c.code not in cfg.excluded_courses
    ]

    def _cur_totals() -> tuple[int, int]:
        tot = earned_sks + sum(catalog.courses[c].credits for c in to_schedule)
        elec = earned_elec_sks + sum(
            catalog.courses[c].credits
            for c in to_schedule
            if catalog.courses[c].category == "elective"
        )
        return tot, elec

    for extra_code in extra_electives:
        tot, elec = _cur_totals()
        need_tot = cfg.min_total_sks is not None and tot < cfg.min_total_sks
        need_elec = cfg.min_elective_sks is not None and elec < cfg.min_elective_sks
        if not (need_tot or need_elec):
            break
        to_schedule |= expand_required_closure(catalog, cnf_map, {extra_code}, passed_all)

    def sort_key(code: str) -> tuple[int, int, int, float, str]:
        c = catalog.courses[code]
        is_retake = 0 if code in failed_courses else 1
        is_mandatory = 0 if code in effective_mandatory or c.category == "core" else 1
        util = filtered_utils.get(code, (0.0, []))[0]
        return (
            is_retake,
            is_mandatory,
            c.default_semester,
            -(c.downstream_count * 0.1 + util),
            code,
        )

    completed_sem: dict[str, int] = {code: 0 for code in passed_all}
    earned_credits = earned_sks
    scheduled_sem: dict[str, int] = {}
    semesters: list[PlannedSemester] = []
    remaining = set(to_schedule)

    # Balanced strategy computes a soft per-semester SKS target
    num_sems = max(1, max_semester - start_sem + 1)
    total_rem_sks = sum(catalog.courses[c].credits for c in remaining)
    balanced_target = max(12, (total_rem_sks + num_sems - 1) // num_sems + 2)

    for sem in range(start_sem, max_semester + 1):
        parity, term_label = term_parity(sem)
        hard_cap = semester_sks_caps.get(sem, default_max_sks)
        cap = (
            min(hard_cap, balanced_target)
            if (cfg.workload_strategy == "balanced" and sem < max_semester)
            else hard_cap
        )
        used = 0
        heavy_used = 0
        sem_courses: list[PlannedCourse] = []
        allow_coreq_here = cfg.allow_final_year_coreq and sem >= max_semester - 1

        # Iterative pass inside the semester if final-year co-req is active
        changed = True
        while changed:
            changed = False
            eligible: list[str] = []
            for code in remaining:
                course = catalog.courses[code]
                if sem in cfg.unavailable_map.get(code, set()):
                    continue
                if not matches_term(course, sem, enforce_term_parity):
                    continue
                if sem < max(earliest_map.get(code, course.earliest_semester), course.min_semester):
                    if not allow_coreq_here:
                        continue
                if sem < min_override.get(code, 1):
                    continue
                if course.min_credits > 0 and earned_credits < course.min_credits:
                    continue

                cnf = cnf_map.get(code)
                clauses = cnf.clauses if cnf else [[p] for p in catalog.prereq_parents.get(code, [])]
                if allow_coreq_here:
                    ok = all(
                        any(
                            (p in completed_sem and completed_sem[p] < sem)
                            or (p in scheduled_sem and scheduled_sem[p] == sem)
                            for p in or_clause
                        )
                        for or_clause in clauses
                    )
                else:
                    ok = all(
                        any(p in completed_sem and completed_sem[p] < sem for p in or_clause)
                        for or_clause in clauses
                    )
                if ok:
                    eligible.append(code)

            eligible.sort(key=sort_key)

            for code in eligible:
                course = catalog.courses[code]
                if used + course.credits > cap:
                    continue
                if (
                    cfg.max_heavy_courses_per_sem is not None
                    and is_heavy_course(course)
                    and heavy_used >= cfg.max_heavy_courses_per_sem
                ):
                    continue
                used += course.credits
                if is_heavy_course(course):
                    heavy_used += 1
                scheduled_sem[code] = sem
                remaining.remove(code)
                sem_courses.append(
                    build_planned_course(
                        course=course,
                        elective_utilities=filtered_utils,
                        failed_courses=failed_courses,
                    )
                )
                if allow_coreq_here:
                    changed = True

        for pc in sem_courses:
            completed_sem[pc.code] = sem
            earned_credits += pc.credits

        semesters.append(
            PlannedSemester(
                semester=sem,
                term_parity=parity,  # type: ignore[arg-type]
                term_label=term_label,
                sks_used=used,
                sks_cap=hard_cap,
                is_overflow=False,
                courses=sem_courses,
            )
        )

    unscheduled = sorted(remaining, key=sort_key)
    tot_planned = earned_sks + sum(catalog.courses[c].credits for c in scheduled_sem)
    elec_planned = earned_elec_sks + sum(
        catalog.courses[c].credits
        for c in scheduled_sem
        if catalog.courses[c].category == "elective"
    )
    sks_ok = (cfg.min_total_sks is None or tot_planned >= cfg.min_total_sks) and (
        cfg.min_elective_sks is None or elec_planned >= cfg.min_elective_sks
    )
    coreq_warnings = detect_coreq_warnings(catalog, cnf_map, scheduled_sem, passed_all)

    return ScheduleResult(
        engine_used="greedy_topological_fallback",
        feasible=len(unscheduled) == 0 and sks_ok,
        semesters=semesters,
        scheduled_sem=scheduled_sem,
        unscheduled=unscheduled,
        coreq_warnings=coreq_warnings,
    )


def build_planned_course(
    course: CourseRecord,
    elective_utilities: dict[str, tuple[float, list[str]]],
    failed_courses: set[str],
) -> PlannedCourse:
    util, closed = elective_utilities.get(course.code, (0.0, []))
    is_retake = course.code in failed_courses
    is_rec_elec = course.category == "elective" and course.code in elective_utilities

    if is_retake:
        reason_tag = "Retake required (failed)"
    elif is_rec_elec:
        reason_tag = "Career-aligned elective"
    elif course.is_bottleneck:
        reason_tag = f"Core bottleneck ({course.downstream_count} downstream)"
    else:
        reason_tag = "Curriculum core"

    return PlannedCourse(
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

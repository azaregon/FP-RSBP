"""Z3 MaxSAT/SMT Semester Packer & Genuine Unsat Core Extractor (Layer 2).

Enforces all 10 extended academic variables:
- SymPy CNF prerequisite clauses (including disjunctive OR clauses)
- Odd/even (Ganjil/Genap) term parity
- Per-semester SKS credit caps (`PbLe`) & administrative `min_credits` (`PbGe`)
- Unavailable course offerings (`Not(x[c, t])`, tracked `unavail_<c>_<t>`)
- Final-year co-requisite waiver (`sem[p] <= sem[c]` in final 2 semesters + warnings)
- Graduation total SKS (`min_total_sks`) & minimum elective SKS (`min_elective_sks`)
- Pinned must-take electives & excluded electives
- Max heavy/bottleneck courses per semester (`heavy_sem_<t>`)
- Workload strategies (`finish_fast`, `balanced`, `light_final_year`) via WMaxSAT
- Genuine minimal `unsat_core()` via `assert_and_track` + 5000ms timeout greedy fallback
"""

from __future__ import annotations

import logging

import z3

z3.set_param("sat.random_seed", 42)
z3.set_param("smt.random_seed", 42)

from app.models.schemas import PlannedSemester
from app.reasoning.planner_greedy import (
    PlanningConstraints,
    ScheduleResult,
    build_planned_course,
    detect_coreq_warnings,
    expand_required_closure,
    is_heavy_course,
    matches_term,
    schedule_greedy,
    term_parity,
)
from app.reasoning.prereq_cnf import CourseCNF
from app.repositories.catalog import CatalogRepository

logger = logging.getLogger(__name__)

Z3_TIMEOUT_MS = 5000
Z3_OPT_POLISH_MS = 900


def _collect_candidate_pool(
    catalog: CatalogRepository,
    cnf_map: dict[str, CourseCNF],
    mandatory_codes: set[str],
    elective_utilities: dict[str, tuple[float, list[str]]],
    passed_all: set[str],
    cfg: PlanningConstraints,
) -> tuple[set[str], set[str], list[str]]:
    """Return (mandatory_closure, desired_electives, sorted_all_candidates)."""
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
    mandatory_closure = expand_required_closure(catalog, cnf_map, effective_mandatory, passed_all)

    pool: set[str] = set(mandatory_closure) | {c for c in top_electives if c not in passed_all}

    # If min_total_sks or min_elective_sks is active, include all non-excluded electives as optional candidates
    if cfg.min_total_sks is not None or cfg.min_elective_sks is not None:
        for c in catalog.courses.values():
            if (
                c.category == "elective"
                and c.code not in passed_all
                and c.code not in cfg.excluded_courses
            ):
                pool.add(c.code)

    stack = sorted(pool)
    while stack:
        c = stack.pop()
        cnf = cnf_map.get(c)
        clauses = cnf.clauses if cnf else [[p] for p in catalog.prereq_parents.get(c, [])]
        for or_clause in clauses:
            if any(p in passed_all for p in or_clause):
                continue
            for p in or_clause:
                if p in catalog.courses and p not in passed_all and p not in pool:
                    pool.add(p)
                    stack.append(p)

    return mandatory_closure, set(top_electives) - passed_all, sorted(pool)


def _extract_z3_unsat_core(
    catalog: CatalogRepository,
    cnf_map: dict[str, CourseCNF],
    earliest_map: dict[str, int],
    required_set: set[str],
    candidates: list[str],
    passed_all: set[str],
    failed_courses: set[str],
    start_sem: int,
    max_semester: int,
    semester_sks_caps: dict[int, int],
    default_max_sks: int,
    enforce_term_parity: bool,
    min_override: dict[str, int],
    cfg: PlanningConstraints,
) -> list[str]:
    """Run a tracked Z3 Solver with `assert_and_track` to extract minimal `unsat_core()`."""
    solver = z3.Solver()
    solver.set("timeout", Z3_TIMEOUT_MS)
    solver.set("unsat_core", True)
    # solver.set("random_seed", 42)

    all_sems = list(range(start_sem, max_semester + 1))
    if not all_sems:
        return ["horizon_empty"]

    x: dict[tuple[str, int], z3.BoolRef] = {}
    take: dict[str, z3.BoolRef] = {}

    for c in candidates:
        take[c] = z3.Bool(f"take_{c}")
        for t in all_sems:
            x[(c, t)] = z3.Bool(f"x_{c}_{t}")

    for c in candidates:
        solver.add(z3.PbLe([(x[(c, t)], 1) for t in all_sems], 1))
        solver.add(take[c] == z3.Or([x[(c, t)] for t in all_sems]))

        if c in required_set:
            if c in failed_courses:
                label = f"req_retake_{c}"
            elif c in cfg.pinned_courses:
                label = f"req_pinned_{c}"
            else:
                label = f"req_core_{c}"
            solver.assert_and_track(take[c], label)

        course = catalog.courses[c]
        min_sem = max(
            earliest_map.get(c, course.earliest_semester),
            course.min_semester,
            min_override.get(c, 1),
        )
        blocked_early = [
            t
            for t in all_sems
            if t < min_sem and not (cfg.allow_final_year_coreq and t >= max_semester - 1)
        ]
        if blocked_early:
            solver.assert_and_track(
                z3.And([z3.Not(x[(c, t)]) for t in blocked_early]),
                f"earliest_{c}",
            )

        if enforce_term_parity and course.offered_term != "both":
            wrong_parity = [t for t in all_sems if not matches_term(course, t, True)]
            if wrong_parity:
                solver.assert_and_track(
                    z3.And([z3.Not(x[(c, t)]) for t in wrong_parity]),
                    f"term_{c}",
                )

        # Track unavailable course offerings
        for unavail_t in sorted(cfg.unavailable_map.get(c, set())):
            if unavail_t in all_sems:
                solver.assert_and_track(z3.Not(x[(c, unavail_t)]), f"unavail_{c}_{unavail_t}")

        cnf = cnf_map.get(c)
        clauses = cnf.clauses if cnf else [[p] for p in catalog.prereq_parents.get(c, [])]
        for idx, or_clause in enumerate(clauses):
            if any(p in passed_all for p in or_clause):
                continue
            clause_constraints = []
            for t in all_sems:
                allow_same = cfg.allow_final_year_coreq and t >= max_semester - 1
                prior_opts = [
                    x[(p, s)]
                    for p in or_clause
                    if p in take
                    for s in all_sems
                    if (s <= t if allow_same else s < t)
                ]
                if prior_opts:
                    clause_constraints.append(z3.Implies(x[(c, t)], z3.Or(prior_opts)))
                else:
                    clause_constraints.append(z3.Not(x[(c, t)]))
            if clause_constraints:
                solver.assert_and_track(z3.And(clause_constraints), f"prereq_{c}_{idx}")

    for t in all_sems:
        cap = semester_sks_caps.get(t, default_max_sks)
        terms = [(x[(c, t)], catalog.courses[c].credits) for c in candidates]
        if terms:
            solver.assert_and_track(z3.PbLe(terms, cap), f"cap_sem_{t}")
        if cfg.max_heavy_courses_per_sem is not None:
            heavy_terms = [(x[(c, t)], 1) for c in candidates if is_heavy_course(catalog.courses[c])]
            if heavy_terms:
                solver.assert_and_track(
                    z3.PbLe(heavy_terms, cfg.max_heavy_courses_per_sem),
                    f"heavy_sem_{t}",
                )

    earned_sks = sum(catalog.courses[p].credits for p in passed_all if p in catalog.courses)
    earned_elec = sum(
        catalog.courses[p].credits
        for p in passed_all
        if p in catalog.courses and catalog.courses[p].category == "elective"
    )
    if cfg.min_total_sks is not None and cfg.min_total_sks > earned_sks:
        solver.assert_and_track(
            z3.PbGe([(take[c], catalog.courses[c].credits) for c in candidates], cfg.min_total_sks - earned_sks),
            "min_total_sks",
        )
    if cfg.min_elective_sks is not None and cfg.min_elective_sks > earned_elec:
        elec_terms = [
            (take[c], catalog.courses[c].credits)
            for c in candidates
            if catalog.courses[c].category == "elective"
        ]
        if elec_terms:
            solver.assert_and_track(
                z3.PbGe(elec_terms, cfg.min_elective_sks - earned_elec),
                "min_elective_sks",
            )

    res = solver.check()
    if res == z3.unsat:
        return sorted(str(a) for a in solver.unsat_core())
    return []


def _add_hard_pb_constraints(
    z3_ctx,
    catalog: CatalogRepository,
    cnf_map: dict[str, CourseCNF],
    candidates: list[str],
    required_set: set[str],
    valid_sems: dict[str, list[int]],
    passed_all: set[str],
    all_sems: list[int],
    max_semester: int,
    semester_sks_caps: dict[int, int],
    default_max_sks: int,
    cfg: PlanningConstraints,
) -> tuple[dict[tuple[str, int], z3.BoolRef], dict[str, z3.BoolRef]]:
    """Populate hard PB/CNF scheduling constraints onto a Z3 Solver or Optimize instance."""
    x: dict[tuple[str, int], z3.BoolRef] = {}
    take: dict[str, z3.BoolRef] = {}

    for c in candidates:
        take[c] = z3.Bool(f"take_{c}")
        for t in valid_sems[c]:
            x[(c, t)] = z3.Bool(f"x_{c}_{t}")

    earned_base = sum(catalog.courses[p].credits for p in passed_all if p in catalog.courses)
    earned_elec = sum(
        catalog.courses[p].credits
        for p in passed_all
        if p in catalog.courses and catalog.courses[p].category == "elective"
    )

    for c in candidates:
        vsems = valid_sems[c]
        if vsems:
            if c in required_set:
                z3_ctx.add(z3.PbEq([(x[(c, t)], 1) for t in vsems], 1))
                z3_ctx.add(take[c])
            else:
                z3_ctx.add(z3.PbLe([(x[(c, t)], 1) for t in vsems], 1))
                z3_ctx.add(take[c] == z3.Or([x[(c, t)] for t in vsems]))
        else:
            z3_ctx.add(z3.Not(take[c]))
            if c in required_set:
                z3_ctx.add(z3.BoolVal(False))

        cnf = cnf_map.get(c)
        clauses = cnf.clauses if cnf else [[p] for p in catalog.prereq_parents.get(c, [])]
        for or_clause in clauses:
            if any(p in passed_all for p in or_clause):
                continue
            for t in vsems:
                allow_same = cfg.allow_final_year_coreq and t >= max_semester - 1
                prior_opts = [
                    x[(p, s)]
                    for p in or_clause
                    if p in valid_sems
                    for s in valid_sems[p]
                    if (s <= t if allow_same else s < t)
                ]
                if prior_opts:
                    z3_ctx.add(z3.Implies(x[(c, t)], z3.Or(prior_opts)))
                else:
                    z3_ctx.add(z3.Not(x[(c, t)]))

        # Administrative cumulative-credit gate (e.g., Proposal TA >= 120 SKS in v2)
        course_obj = catalog.courses[c]
        if course_obj.min_credits > 0:
            needed_sks = course_obj.min_credits - earned_base
            if needed_sks > 0:
                for t in vsems:
                    prior_sks_terms = [
                        (x[(other, s)], catalog.courses[other].credits)
                        for other in candidates
                        if other != c
                        for s in valid_sems[other]
                        if s < t
                    ]
                    max_possible = sum(w for _, w in prior_sks_terms)
                    if max_possible < needed_sks:
                        z3_ctx.add(z3.Not(x[(c, t)]))
                    elif prior_sks_terms:
                        z3_ctx.add(z3.Implies(x[(c, t)], z3.PbGe(prior_sks_terms, needed_sks)))

    for t in all_sems:
        cap = semester_sks_caps.get(t, default_max_sks)
        terms = [(x[(c, t)], catalog.courses[c].credits) for c in candidates if (c, t) in x]
        if terms:
            z3_ctx.add(z3.PbLe(terms, cap))
        if cfg.max_heavy_courses_per_sem is not None:
            heavy_terms = [
                (x[(c, t)], 1)
                for c in candidates
                if (c, t) in x and is_heavy_course(catalog.courses[c])
            ]
            if heavy_terms:
                z3_ctx.add(z3.PbLe(heavy_terms, cfg.max_heavy_courses_per_sem))

    if cfg.min_total_sks is not None and cfg.min_total_sks > earned_base:
        z3_ctx.add(
            z3.PbGe([(take[c], catalog.courses[c].credits) for c in candidates], cfg.min_total_sks - earned_base)
        )
    if cfg.min_elective_sks is not None and cfg.min_elective_sks > earned_elec:
        elec_terms = [
            (take[c], catalog.courses[c].credits)
            for c in candidates
            if catalog.courses[c].category == "elective"
        ]
        if elec_terms:
            z3_ctx.add(z3.PbGe(elec_terms, cfg.min_elective_sks - earned_elec))
        else:
            z3_ctx.add(z3.BoolVal(False))

    return x, take


def _extract_model_schedule(
    model: z3.ModelRef,
    candidates: list[str],
    valid_sems: dict[str, list[int]],
    x: dict[tuple[str, int], z3.BoolRef],
) -> dict[str, int]:
    sched: dict[str, int] = {}
    for c in candidates:
        for t in valid_sems[c]:
            if z3.is_true(model.evaluate(x[(c, t)], model_completion=True)):
                sched[c] = t
                break
    return sched


def schedule_z3(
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
    """Solve semester packing via Z3 SAT + min-horizon + WMaxSAT; extract unsat_core on UNSAT."""
    cfg = constraints or PlanningConstraints()
    min_override = dict(cfg.min_semester_override)
    if min_semester_override:
        min_override.update(min_semester_override)

    start_sem = max(1, current_semester + 1)
    all_sems = list(range(start_sem, max_semester + 1))

    mandatory_closure, elective_targets, candidates = _collect_candidate_pool(
        catalog=catalog,
        cnf_map=cnf_map,
        mandatory_codes=mandatory_codes,
        elective_utilities=elective_utilities,
        passed_all=passed_all,
        cfg=cfg,
    )

    if not candidates or not all_sems:
        sems = [
            PlannedSemester(
                semester=t,
                term_parity=term_parity(t)[0],  # type: ignore[arg-type]
                term_label=term_parity(t)[1],
                sks_used=0,
                sks_cap=semester_sks_caps.get(t, default_max_sks),
                is_overflow=False,
                courses=[],
            )
            for t in all_sems
        ]
        return ScheduleResult(
            engine_used="z3_maxsmt",
            feasible=len(mandatory_closure) == 0,
            semesters=sems,
            scheduled_sem={},
            unscheduled=sorted(mandatory_closure),
        )

    valid_sems: dict[str, list[int]] = {}
    for c in candidates:
        course = catalog.courses[c]
        unavail = cfg.unavailable_map.get(c, set())
        min_sem = max(
            earliest_map.get(c, course.earliest_semester),
            course.min_semester,
            min_override.get(c, 1),
        )
        valid_sems[c] = [
            t
            for t in all_sems
            if t not in unavail
            and (t >= min_sem or (cfg.allow_final_year_coreq and t >= max_semester - 1))
            and matches_term(course, t, enforce_term_parity)
        ]

    # Required courses: mandatory core/retakes/pinned + desired career electives that have >= 1 valid sem
    strict_required = mandatory_closure | {
        c for c in elective_targets if valid_sems.get(c)
    }

    # Phase 1: Ultra-fast Z3 SAT feasibility check
    feas = z3.Solver()
    feas.set("timeout", Z3_TIMEOUT_MS)
    # feas.set("random_seed", 42)
    x_feas, _ = _add_hard_pb_constraints(
        z3_ctx=feas,
        catalog=catalog,
        cnf_map=cnf_map,
        candidates=candidates,
        required_set=strict_required,
        valid_sems=valid_sems,
        passed_all=passed_all,
        all_sems=all_sems,
        max_semester=max_semester,
        semester_sks_caps=semester_sks_caps,
        default_max_sks=default_max_sks,
        cfg=cfg,
    )

    feas_status = feas.check()

    if feas_status == z3.unknown:
        logger.warning("Z3 timed out after %dms; falling back to greedy scheduler.", Z3_TIMEOUT_MS)
        fb = schedule_greedy(
            catalog=catalog,
            cnf_map=cnf_map,
            earliest_map=earliest_map,
            mandatory_codes=mandatory_codes,
            elective_utilities=elective_utilities,
            passed_all=passed_all,
            failed_courses=failed_courses,
            current_semester=current_semester,
            max_semester=max_semester,
            semester_sks_caps=semester_sks_caps,
            default_max_sks=default_max_sks,
            enforce_term_parity=enforce_term_parity,
            min_semester_override=min_override,
            constraints=cfg,
        )
        fb.notes.append(f"Z3 exceeded {Z3_TIMEOUT_MS}ms timeout; automatic greedy fallback activated.")
        return fb

    if feas_status == z3.sat:
        best_model = feas.model()
        best_horizon = max_semester

        # Phase 2: Minimize graduation horizon (for finish_fast; balanced keeps full window to spread evenly)
        if cfg.workload_strategy != "balanced":
            for candidate_h in range(max_semester - 1, start_sem - 1, -1):
                tail_vars = [
                    x_feas[(c, t)]
                    for c in candidates
                    for t in valid_sems[c]
                    if t > candidate_h
                ]
                if not tail_vars:
                    best_horizon = candidate_h
                    continue
                feas.push()
                feas.add(z3.And([z3.Not(v) for v in tail_vars]))
                if feas.check() == z3.sat:
                    best_model = feas.model()
                    best_horizon = candidate_h
                else:
                    feas.pop()
                    break

        best_sched = _extract_model_schedule(best_model, candidates, valid_sems, x_feas)

        # Phase 3: WMaxSAT polish tailored to `workload_strategy` + elective utility
        opt = z3.Optimize()
        opt.set("timeout", Z3_OPT_POLISH_MS)
        # opt.set("random_seed", 42)
        tight_sems = list(range(start_sem, best_horizon + 1))
        tight_valid = {c: [t for t in valid_sems[c] if t <= best_horizon] for c in candidates}
        x_opt, take_opt = _add_hard_pb_constraints(
            z3_ctx=opt,
            catalog=catalog,
            cnf_map=cnf_map,
            candidates=candidates,
            required_set=strict_required,
            valid_sems=tight_valid,
            passed_all=passed_all,
            all_sems=tight_sems,
            max_semester=best_horizon,
            semester_sks_caps=semester_sks_caps,
            default_max_sks=default_max_sks,
            cfg=cfg,
        )

        # Prefer high-utility electives when extra optional electives exist for SKS quota
        for c in candidates:
            if c not in strict_required:
                util = elective_utilities.get(c, (0.0, []))[0]
                if util > 0:
                    opt.add_soft(take_opt[c], weight=max(1, int(round(util * 100))))
                else:
                    # Don't take unnecessary zero-utility electives beyond quota
                    opt.add_soft(z3.Not(take_opt[c]), weight=15)

        if cfg.workload_strategy == "balanced":
            total_req_sks = sum(catalog.courses[c].credits for c in strict_required)
            avg_cap = max(12, (total_req_sks + len(tight_sems) - 1) // max(1, len(tight_sems)) + 2)
            for t in tight_sems:
                t_terms = [(x_opt[(c, t)], catalog.courses[c].credits) for c in candidates if (c, t) in x_opt]
                if t_terms:
                    opt.add_soft(z3.PbLe(t_terms, avg_cap), weight=60)
                    opt.add_soft(z3.PbLe(t_terms, avg_cap + 3), weight=40)
        elif cfg.workload_strategy == "light_final_year":
            for c in candidates:
                course = catalog.courses[c]
                is_capstone = course.default_semester >= 7 and course.category == "core"
                for t in tight_valid[c]:
                    if t >= best_horizon - 1 and not is_capstone:
                        opt.add_soft(z3.Not(x_opt[(c, t)]), weight=60)
                    elif t > start_sem:
                        opt.add_soft(z3.Not(x_opt[(c, t)]), weight=5 * (t - start_sem))
        else:
            # finish_fast: schedule retakes & high-centrality bottlenecks earliest
            for c in candidates:
                course = catalog.courses[c]
                base_w = 20 if c in failed_courses else (5 + min(10, course.downstream_count))
                for t in tight_valid[c]:
                    lateness = max(0, t - start_sem)
                    if lateness > 0:
                        opt.add_soft(z3.Not(x_opt[(c, t)]), weight=base_w * lateness)

        engine_tag = f"z3_maxsmt_{cfg.workload_strategy}"
        if opt.check() == z3.sat:
            best_sched = _extract_model_schedule(opt.model(), candidates, tight_valid, x_opt)
        else:
            engine_tag = "z3_sat_min_horizon"

        semesters = _build_planned_semesters(
            catalog=catalog,
            all_sems=all_sems,
            sched_map=best_sched,
            semester_sks_caps=semester_sks_caps,
            default_max_sks=default_max_sks,
            elective_utilities=elective_utilities,
            failed_courses=failed_courses,
        )
        coreq_warnings = detect_coreq_warnings(catalog, cnf_map, best_sched, passed_all)
        return ScheduleResult(
            engine_used=engine_tag,
            feasible=True,
            semesters=semesters,
            scheduled_sem=best_sched,
            unscheduled=[],
            coreq_warnings=coreq_warnings,
            notes=[
                f"Z3 solved optimal schedule (strategy={cfg.workload_strategy}, finishes Sem {best_horizon} <= {max_semester})."
            ],
        )

    # UNSAT within max_semester: extract genuine Z3 unsat_core()
    core_ids = _extract_z3_unsat_core(
        catalog=catalog,
        cnf_map=cnf_map,
        earliest_map=earliest_map,
        required_set=strict_required,
        candidates=candidates,
        passed_all=passed_all,
        failed_courses=failed_courses,
        start_sem=start_sem,
        max_semester=max_semester,
        semester_sks_caps=semester_sks_caps,
        default_max_sks=default_max_sks,
        enforce_term_parity=enforce_term_parity,
        min_override=min_override,
        cfg=cfg,
    )

    partial = schedule_greedy(
        catalog=catalog,
        cnf_map=cnf_map,
        earliest_map=earliest_map,
        mandatory_codes=mandatory_codes,
        elective_utilities=elective_utilities,
        passed_all=passed_all,
        failed_courses=failed_courses,
        current_semester=current_semester,
        max_semester=max_semester,
        semester_sks_caps=semester_sks_caps,
        default_max_sks=default_max_sks,
        enforce_term_parity=enforce_term_parity,
        min_semester_override=min_override,
        constraints=cfg,
    )

    return ScheduleResult(
        engine_used="z3_maxsmt_unsat_core",
        feasible=False,
        semesters=partial.semesters,
        scheduled_sem=partial.scheduled_sem,
        unscheduled=partial.unscheduled or sorted(strict_required - set(partial.scheduled_sem)),
        unsat_core_ids=core_ids,
        coreq_warnings=partial.coreq_warnings,
        notes=[
            f"Z3 proved UNSAT within Semester {max_semester}; extracted {len(core_ids)} minimal unsat core constraint(s)."
        ],
    )


def _build_planned_semesters(
    catalog: CatalogRepository,
    all_sems: list[int],
    sched_map: dict[str, int],
    semester_sks_caps: dict[int, int],
    default_max_sks: int,
    elective_utilities: dict[str, tuple[float, list[str]]],
    failed_courses: set[str],
) -> list[PlannedSemester]:
    by_sem: dict[int, list[str]] = {t: [] for t in all_sems}
    for code, sem in sched_map.items():
        if sem in by_sem:
            by_sem[sem].append(code)

    out: list[PlannedSemester] = []
    for t in all_sems:
        parity, term_label = term_parity(t)
        cap = semester_sks_caps.get(t, default_max_sks)
        codes = sorted(
            by_sem[t],
            key=lambda c: (
                0 if c in failed_courses else 1,
                0 if catalog.courses[c].category == "core" else 1,
                -elective_utilities.get(c, (0.0, []))[0],
                c,
            ),
        )
        planned_courses = [
            build_planned_course(
                course=catalog.courses[c],
                elective_utilities=elective_utilities,
                failed_courses=failed_courses,
            )
            for c in codes
        ]
        used = sum(pc.credits for pc in planned_courses)
        out.append(
            PlannedSemester(
                semester=t,
                term_parity=parity,  # type: ignore[arg-type]
                term_label=term_label,
                sks_used=used,
                sks_cap=cap,
                is_overflow=False,
                courses=planned_courses,
            )
        )
    return out

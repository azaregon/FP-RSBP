"""Unit & integration tests for Layer 2 Hybrid Reasoning Engine (Bara).

Covers:
- SymPy Boolean Prerequisite CNF parser (`prereq_cnf.py`)
- SWI-Prolog / FOL inference rules (`rules.pl` + `prolog_engine.py`)
- Neo4j Cypher/GDS analytics fallback (`neo4j_client.py`)
- Z3 MaxSMT semester packer + genuine `unsat_core()` (`planner_z3.py`)
- Greedy topological fallback (`planner_greedy.py`)
- Live `HybridReasoningEngine` via `LiveReasoningProvider`
"""

from __future__ import annotations

import pytest

from app.config import settings
from app.models.schemas import PlanGenerateRequest, PlanOptions, TranscriptEntry
from app.providers.live_provider import LiveReasoningProvider
from app.reasoning.neo4j_client import Neo4jReasoningClient
from app.reasoning.prereq_cnf import build_catalog_cnf_map, parse_prereq_expr_to_cnf
from app.reasoning.prolog_engine import PrologInferenceEngine
from app.repositories.catalog import CatalogRepository


@pytest.fixture(scope="module")
def catalog() -> CatalogRepository:
    return CatalogRepository(settings.data_dir)


def test_sympy_cnf_compound_boolean_expressions() -> None:
    # A & (B | C) -> [[A], [B, C]]
    clauses = parse_prereq_expr_to_cnf("EF234101 & (EF234202 | EF234203)")
    assert clauses == [["EF234101"], ["EF234202", "EF234203"]]

    # Distributive law: (A & B) | C -> (A | C) & (B | C)
    dist = parse_prereq_expr_to_cnf("(A AND B) OR C")
    assert dist == [["A", "C"], ["B", "C"]]

    # Unicode operators
    uni = parse_prereq_expr_to_cnf("EF234103 ∧ EF234713")
    assert uni == [["EF234103"], ["EF234713"]]

    # Rejects arbitrary unsafe characters
    with pytest.raises(ValueError):
        parse_prereq_expr_to_cnf("__import__('os').system('echo hack')")


def test_prolog_fol_rules_and_disjunctive_cnf(catalog: CatalogRepository) -> None:
    cnf_map = build_catalog_cnf_map(catalog)
    engine = PrologInferenceEngine(catalog, cnf_map)

    # Rani-style transcript: passed EF234101 (A), EF234201 (C - weak!), failed EF234103 (E)
    transcript = [
        TranscriptEntry(course_code="EF234101", grade="A"),
        TranscriptEntry(course_code="EF234201", grade="C"),
        TranscriptEntry(course_code="EF234103", grade="E", status="FAILED"),
    ]
    res = engine.infer(
        transcript=transcript,
        profession_id="PROF_DS",
        pass_threshold="C",
        skill_threshold="B",
    )

    assert "SK01" in res.has_skill  # EF234101 grade A >= B
    assert "SK02" not in res.has_skill  # EF234201 grade C < B
    assert "SK02" in res.weak_skill  # Flagged weak, NOT blocking
    assert "EF234302" in res.eligible_courses  # Unlocked by EF234201 (C >= pass_threshold)
    assert "SK03" in res.skill_gaps  # Failed EF234103
    assert ("EF234103", "EF234713") in res.blocked_pairs  # Blocked Komputasi Kuantum


def test_neo4j_client_analytics_and_q1_closure(catalog: CatalogRepository) -> None:
    client = Neo4jReasoningClient(catalog)
    snap = client.get_analytics()
    assert snap.earliest_semester["EF234101"] == 1
    assert snap.earliest_semester["EF234201"] >= 2
    assert snap.downstream_counts["EF234101"] >= 20

    ds_closure = client.get_profession_closure("PROF_DS")
    assert {
        "EF234101",
        "EF234103",
        "EF234104",
        "EF234406",
        "EF234518",
        "EF234611",
        "EF234619",
        "EF234706",
    }.issubset(set(ds_closure))
    assert "EF234511" not in set(ds_closure)


def test_z3_live_provider_optimal_and_unsat_core(catalog: CatalogRepository) -> None:
    provider = LiveReasoningProvider(catalog)
    assert provider.is_live_ready is True

    # 1. Standard live Z3 plan for Budi (Cybersecurity)
    budi = next(p for p in catalog.presets if p.id == "STU_BUDI")
    resp = provider.generate_plan(
        PlanGenerateRequest(
            current_semester=budi.current_semester,
            transcript=budi.transcript,
            target_profession="PROF_CS",
            default_max_sks=24,
            options=PlanOptions(planner_engine="z3", max_semester=8),
        )
    )
    assert resp.status in {"optimal", "extended"}
    assert "z3_maxsmt" in resp.reasoning_trace.engine_used
    assert len(resp.reasoning_trace.sympy_cnf_clauses) > 0

    # 2. Force UNSAT with tight 12 SKS cap and verify genuine Z3 unsat_core extraction
    unsat_resp = provider.generate_plan(
        PlanGenerateRequest(
            current_semester=3,
            transcript=[
                TranscriptEntry(course_code="EF234101", grade="A"),
                TranscriptEntry(course_code="EF234201", grade="A"),
            ],
            target_profession="PROF_DS",
            default_max_sks=12,
            options=PlanOptions(planner_engine="z3", max_semester=8),
        )
    )
    assert unsat_resp.status in {"extended", "infeasible"}
    assert unsat_resp.unsat_diagnostics is not None
    assert unsat_resp.unsat_diagnostics.is_infeasible is True
    assert len(unsat_resp.unsat_diagnostics.unsat_core_ids) >= 1
    assert any(
        cid.startswith(("cap_sem_", "req_", "term_", "prereq_"))
        for cid in unsat_resp.unsat_diagnostics.unsat_core_ids
    )

    # 3. Verify Greedy fallback mode works cleanly too
    greedy_resp = provider.generate_plan(
        PlanGenerateRequest(
            current_semester=budi.current_semester,
            transcript=budi.transcript,
            target_profession="PROF_CS",
            default_max_sks=24,
            options=PlanOptions(planner_engine="greedy", max_semester=8),
        )
    )
    assert greedy_resp.reasoning_trace.engine_used == "greedy_topological_fallback"


def test_v2_enriched_knowledge_base_compatibility() -> None:
    """Verify Layer 2 + CatalogRepository seamlessly run on Ananda's v2/import/ KB."""
    from pathlib import Path

    v2_dir = Path(__file__).resolve().parents[2] / "v2" / "import"
    if not v2_dir.exists():
        pytest.skip("v2/import directory not present")

    v2_catalog = CatalogRepository(v2_dir)
    assert len(v2_catalog.courses) == 109
    assert len(v2_catalog.skills) == 38
    assert v2_catalog.has_cycles is False
    # Verify v2 administrative gates loaded
    assert v2_catalog.courses["EF234603"].min_semester == 4
    assert v2_catalog.courses["EF234702"].min_credits == 120
    # Verify real job-posting counts aggregated from job_requires_skill.csv
    ds_reqs = v2_catalog.required_by_profession["PROF_DS"]
    assert any(r.job_freq_count > 0 for r in ds_reqs)

    provider = LiveReasoningProvider(v2_catalog)
    budi = next(p for p in v2_catalog.presets if p.id == "STU_BUDI")
    resp = provider.generate_plan(
        PlanGenerateRequest(
            current_semester=budi.current_semester,
            transcript=budi.transcript,
            target_profession="PROF_CS",
            default_max_sks=24,
            options=PlanOptions(planner_engine="z3", max_semester=8),
        )
    )
    assert resp.status in {"optimal", "extended"}
    active = resp.extended_plan or resp.semesters
    sem_of = {pc.code: s.semester for s in active for pc in s.courses}
    if "EF234603" in sem_of:
        assert sem_of["EF234603"] >= 4


def test_extended_variables_unavailable_coreq_hybrid_and_quotas(catalog: CatalogRepository) -> None:
    """Verify all 10 extended ITS academic variables in live Z3 + Prolog engine."""
    from app.models.schemas import SimulatedFailure, UnavailableOffering, WhatIfRequest

    provider = LiveReasoningProvider(catalog)
    budi = next(p for p in catalog.presets if p.id == "STU_BUDI")

    # 1. Unavailable offering + Pinned/Excluded + Internship semester + Max heavy courses + Balanced
    resp = provider.generate_plan(
        PlanGenerateRequest(
            current_semester=4,
            transcript=[
                *budi.transcript,
                # Mark EF234502 as currently IN_PROGRESS this semester
                TranscriptEntry(course_code="EF234502", grade="B", status="IN_PROGRESS"),
                # Cross-track elective already taken (Data Scientist elective while targeting Cybersec!)
                TranscriptEntry(course_code="EF234518", grade="A", status="PASSED"),
            ],
            target_profession="PROF_CS",
            default_max_sks=24,
            options=PlanOptions(
                planner_engine="z3",
                max_semester=8,
                secondary_profession="PROF_DS",
                unavailable_offerings=[UnavailableOffering(course_code="EF234604", semester=6)],
                pinned_courses=["EF234601"],  # Must take Mobile Dev
                excluded_courses=["EF234705"],  # Avoid Digital Forensics
                internship_semester=7,
                internship_sks_cap=9,
                max_heavy_courses_per_sem=3,
                min_elective_sks=9,
                workload_strategy="balanced",
            ),
        )
    )

    active = resp.extended_plan or resp.semesters
    sem_of = {pc.code: s.semester for s in active for pc in s.courses}
    sks_by_sem = {s.semester: s.sks_used for s in active}

    # In-progress course is NOT re-scheduled
    assert "EF234502" not in sem_of
    # Unavailable offering respected: EF234604 must NOT be placed in Semester 6
    assert sem_of.get("EF234604") != 6
    # Pinned elective included; excluded elective omitted
    assert "EF234601" in sem_of
    assert "EF234705" not in sem_of
    # Internship semester cap respected (Sem 7 <= 9 SKS)
    assert sks_by_sem.get(7, 0) <= 9
    # Secondary hybrid track echoed
    assert resp.secondary_profession is not None
    assert resp.secondary_profession.id == "PROF_DS"
    # Multi-track advisory detected cross-track elective EF234518 (Penambangan Data)
    assert resp.multi_track_advisory is not None
    assert resp.multi_track_advisory.detected is True
    assert "EF234518" in resp.multi_track_advisory.cross_track_electives_taken
    # Max heavy courses per semester respected
    for s in active:
        heavy_cnt = sum(1 for pc in s.courses if pc.credits >= 4 or pc.is_bottleneck)
        assert heavy_cnt <= 3

    # 2. Final-year co-requisite waiver: student in Sem 6 missing a 3-course core chain
    # EF234201 -> EK234201 -> EF234406 packed into Sem 7-8 with max_semester=8, parity off
    coreq_resp = provider.generate_plan(
        PlanGenerateRequest(
            current_semester=6,
            transcript=[
                TranscriptEntry(course_code=c.code, grade="A", status="PASSED")
                for c in catalog.courses.values()
                if c.category == "core" and c.code not in {"EF234201", "EK234201", "EF234406"}
            ],
            target_profession="PROF_DS",
            default_max_sks=24,
            options=PlanOptions(
                planner_engine="z3",
                max_semester=8,
                enforce_term_parity=False,
                allow_final_year_coreq=True,
            ),
        )
    )
    assert coreq_resp.status == "optimal"
    # 3-step chain EF234201 -> EK234201 -> EF234406 packed into 2 semesters (7 & 8) requires >= 1 coreq warning!
    assert len(coreq_resp.coreq_warnings) >= 1

    # 3. What-If with IPS credit penalty (-4 SKS on next semester) + unavailable offering mode
    wi_resp = provider.simulate_what_if(
        WhatIfRequest(
            current_semester=4,
            transcript=budi.transcript,
            target_profession="PROF_CS",
            default_max_sks=24,
            ips_sks_penalty=4,
            simulated_failures=[
                SimulatedFailure(course_code="EF234303", mode="fail"),
                SimulatedFailure(course_code="EF234604", mode="unavailable", semester=6),
            ],
        )
    )
    assert wi_resp.next_semester_cap_before == 24
    assert wi_resp.next_semester_cap_after == 20
    rev_sem_of = {pc.code: s.semester for s in wi_resp.revised_plan for pc in s.courses}
    assert rev_sem_of.get("EF234604") != 6


def test_religion_course_mutual_exclusivity_live_and_mock(catalog: CatalogRepository) -> None:
    """Only the selected MK Agama is scheduled; all six remain in the catalog."""
    from app.models.schemas import (
        RELIGION_COURSE_BY_KEY,
        RELIGION_COURSES,
        WhatIfRequest,
    )
    from app.providers.mock_provider import MockReasoningProvider

    assert len(RELIGION_COURSES) == 6
    assert set(RELIGION_COURSE_BY_KEY.values()) == set(RELIGION_COURSES)
    assert all(code in catalog.courses for code in RELIGION_COURSES)
    assert len(catalog.courses) == 109

    for provider in (LiveReasoningProvider(catalog), MockReasoningProvider(catalog)):
        # Default Islam selection schedules only UG234901.
        # Pinning another religion must be ignored due to mutual exclusivity.
        resp = provider.generate_plan(
            PlanGenerateRequest(
                current_semester=3,
                transcript=[],
                target_profession="PROF_DS",
                default_max_sks=24,
                options=PlanOptions(
                    planner_engine="greedy",
                    max_semester=8,
                    pinned_courses=["UG234902"],
                ),
            )
        )
        active = resp.extended_plan or resp.semesters
        scheduled = {pc.code for s in active for pc in s.courses}
        assert scheduled & set(RELIGION_COURSES) == {"UG234901"}

        # Selecting Buddha schedules only UG234905.
        resp_buddha = provider.generate_plan(
            PlanGenerateRequest(
                current_semester=3,
                transcript=[],
                target_profession="PROF_DS",
                religion="buddha",
                default_max_sks=24,
                options=PlanOptions(planner_engine="greedy", max_semester=8),
            )
        )
        active_buddha = resp_buddha.extended_plan or resp_buddha.semesters
        scheduled_buddha = {pc.code for s in active_buddha for pc in s.courses}
        assert scheduled_buddha & set(RELIGION_COURSES) == {"UG234905"}

        # Passing any other religion course satisfies the requirement; none is scheduled.
        resp_passed = provider.generate_plan(
            PlanGenerateRequest(
                current_semester=3,
                transcript=[TranscriptEntry(course_code="UG234903", grade="A", status="PASSED")],
                target_profession="PROF_DS",
                religion="islam",
                default_max_sks=24,
                options=PlanOptions(planner_engine="greedy", max_semester=8),
            )
        )
        active_passed = resp_passed.extended_plan or resp_passed.semesters
        scheduled_passed = {pc.code for s in active_passed for pc in s.courses}
        assert scheduled_passed & set(RELIGION_COURSES) == set()

        # What-If preserves religion selection for baseline and revised plans.
        wi = provider.simulate_what_if(
            WhatIfRequest(
                current_semester=3,
                transcript=[],
                target_profession="PROF_DS",
                religion="katolik",
                default_max_sks=24,
                simulated_failures=[],
            )
        )
        for active_plan in (wi.baseline_plan, wi.revised_plan):
            codes = {pc.code for s in active_plan for pc in s.courses}
            assert codes & set(RELIGION_COURSES) == {"UG234903"}



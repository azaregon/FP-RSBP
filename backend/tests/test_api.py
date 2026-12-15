"""End-to-end API & contract tests for Study Path Planner Layer 3 backend."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture(scope="module")
def client() -> TestClient:
    app = create_app()
    with TestClient(app) as tc:
        yield tc


def test_health_endpoint(client: TestClient) -> None:
    resp = client.get("/api/v1/health")
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] == "ok"
    assert data["reasoning_mode"] in {"mock", "live"}
    assert data["graph_stats"]["courses"] == 109
    assert data["graph_stats"]["professions"] == 8
    assert data["graph_stats"]["skills"] == 38
    assert data["graph_stats"]["prerequisite_cycles"] == 0
    for key in ("neo4j", "gds", "prolog", "sympy", "z3"):
        assert key in data["components"]


def test_catalog_endpoint(client: TestClient) -> None:
    resp = client.get("/api/v1/catalog")
    assert resp.status_code == 200
    data = resp.json()
    assert len(data["courses"]) == 109
    assert len(data["professions"]) == 8
    assert len(data["topics"]) == 9
    assert len(data["presets"]) == 3

    preset_ids = {p["id"] for p in data["presets"]}
    assert {"STU_RANI", "STU_BUDI", "STU_SARI"}.issubset(preset_ids)

    # Verify safe defaults applied (offered_term & source present on all courses)
    for c in data["courses"]:
        assert c["offered_term"] in {"odd", "even", "both"}
        assert c["source"]


def test_plan_generate_rani_failed_linear_algebra(client: TestClient) -> None:
    catalog = client.get("/api/v1/catalog").json()
    rani = next(p for p in catalog["presets"] if p["id"] == "STU_RANI")

    resp = client.post(
        "/api/v1/plan/generate",
        json={
            "current_semester": rani["current_semester"],
            "transcript": rani["transcript"],
            "target_profession": "PROF_DS",
            "default_max_sks": 24,
            "options": {
                "skill_threshold": "B",
                "pass_threshold": "C",
                "enforce_term_parity": True,
                "planner_engine": "z3",
                "max_semester": 8,
            },
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] in {"optimal", "extended"}
    assert data["target_profession"]["id"] == "PROF_DS"

    # Rani failed EF234103 (Aljabar Linier, odd term): must block EF234204 (Komputasi Numerik)
    blocked_codes = {b["blocked_course_code"] for b in data["blocked_courses"]}
    assert "EF234204" in blocked_codes
    assert "EF234713" not in blocked_codes
    assert "EF234406" not in blocked_codes

    # Verify EF234103 retake is scheduled on an odd term strictly before EF234204
    active_plan = data["extended_plan"] or data["semesters"]
    sem_of = {c["code"]: s["semester"] for s in active_plan for c in s["courses"]}
    assert "EF234103" in sem_of
    assert "EF234204" in sem_of
    assert sem_of["EF234103"] < sem_of["EF234204"]
    assert sem_of["EF234103"] % 2 == 1  # Odd term parity preserved

    # Every planned course must have non-empty explanation and provenance sources
    for code in sem_of:
        assert code in data["explanations"]
        assert len(data["explanations"][code]["sources"]) >= 1


def test_religion_course_mutual_exclusivity(client: TestClient) -> None:
    religion_codes = {
        "UG234901",
        "UG234902",
        "UG234903",
        "UG234904",
        "UG234905",
        "UG234906",
    }
    expected_by_religion = {
        "islam": "UG234901",
        "kristen": "UG234902",
        "katolik": "UG234903",
        "hindu": "UG234904",
        "buddha": "UG234905",
        "khonghucu": "UG234906",
    }

    # Default religion is Islam: exactly one MK Agama is scheduled.
    resp = client.post(
        "/api/v1/plan/generate",
        json={
            "current_semester": 3,
            "transcript": [],
            "target_profession": "PROF_DS",
            "default_max_sks": 24,
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    active = data["extended_plan"] or data["semesters"]
    scheduled_religion = {
        pc["code"] for sem in active for pc in sem["courses"] if pc["code"] in religion_codes
    }
    assert scheduled_religion == {"UG234901"}

    # Each religion selection schedules only its own MK Agama.
    for religion_key, expected_code in expected_by_religion.items():
        resp = client.post(
            "/api/v1/plan/generate",
            json={
                "current_semester": 3,
                "transcript": [],
                "target_profession": "PROF_DS",
                "religion": religion_key,
                "default_max_sks": 24,
                "options": {
                    "planner_engine": "z3",
                    "max_semester": 8,
                    # Pinning another religion must not override mutual exclusivity.
                    "pinned_courses": ["UG234902"],
                },
            },
        )
        assert resp.status_code == 200
        data = resp.json()
        active = data["extended_plan"] or data["semesters"]
        scheduled_religion = {
            pc["code"] for sem in active for pc in sem["courses"] if pc["code"] in religion_codes
        }
        assert scheduled_religion == {expected_code}, religion_key

    # If the transcript already passed a religion course, no additional MK Agama is scheduled.
    resp = client.post(
        "/api/v1/plan/generate",
        json={
            "current_semester": 3,
            "transcript": [{"course_code": "UG234902", "grade": "A", "status": "PASSED"}],
            "target_profession": "PROF_DS",
            "religion": "islam",
            "default_max_sks": 24,
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    active = data["extended_plan"] or data["semesters"]
    scheduled_religion = {
        pc["code"] for sem in active for pc in sem["courses"] if pc["code"] in religion_codes
    }
    assert scheduled_religion == set()

    # What-If requests preserve the selected religion in both baseline and revised plans.
    wi = client.post(
        "/api/v1/plan/what-if",
        json={
            "current_semester": 3,
            "transcript": [],
            "target_profession": "PROF_DS",
            "religion": "hindu",
            "default_max_sks": 24,
            "simulated_failures": [{"course_code": "EF234303", "mode": "fail"}],
        },
    )
    assert wi.status_code == 200
    wi_data = wi.json()
    for plan_key in ("baseline_plan", "revised_plan"):
        scheduled_religion = {
            pc["code"]
            for sem in wi_data[plan_key]
            for pc in sem["courses"]
            if pc["code"] in religion_codes
        }
        assert scheduled_religion == {"UG234904"}, plan_key


def test_dual_grade_semantics_weak_skill_does_not_block(client: TestClient) -> None:
    # Grade C in EF234101 unlocks EF234201, does not force retake, flags SK01 as weak
    resp = client.post(
        "/api/v1/plan/generate",
        json={
            "current_semester": 1,
            "transcript": [
                {"course_code": "EF234101", "grade": "C", "semester": 1},
            ],
            "target_profession": "PROF_DS",
            "default_max_sks": 24,
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    weak_ids = {s["skill_id"] for s in data["skill_summary"]["weak"]}
    mastered_ids = {s["skill_id"] for s in data["skill_summary"]["mastered"]}
    assert "SK01" in weak_ids
    assert "SK01" not in mastered_ids

    # EF234101 is NOT forced into retake, and EF234201 is unlocked in Semester 2
    active = data["extended_plan"] or data["semesters"]
    sem_of = {c["code"]: s["semester"] for s in active for c in s["courses"]}
    assert "EF234101" not in sem_of
    assert sem_of.get("EF234201") == 2


def test_unsat_diagnostics_and_extended_horizon(client: TestClient) -> None:
    # Very low SKS cap (12 SKS) forces infeasibility by Sem 8 and triggers unsat diagnostics + extended plan
    resp = client.post(
        "/api/v1/plan/generate",
        json={
            "current_semester": 3,
            "transcript": [
                {"course_code": "EF234101", "grade": "A"},
                {"course_code": "EF234201", "grade": "A"},
            ],
            "target_profession": "PROF_DS",
            "default_max_sks": 12,
            "options": {"max_semester": 8},
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["status"] in {"extended", "infeasible"}
    assert data["unsat_diagnostics"] is not None
    assert data["unsat_diagnostics"]["is_infeasible"] is True
    assert len(data["unsat_diagnostics"]["remediation_hints"]) >= 1
    assert data["extended_plan"] is not None


def test_what_if_failure_cascade_and_diff(client: TestClient) -> None:
    catalog = client.get("/api/v1/catalog").json()
    budi = next(p for p in catalog["presets"] if p["id"] == "STU_BUDI")

    resp = client.post(
        "/api/v1/plan/what-if",
        json={
            "current_semester": budi["current_semester"],
            "transcript": budi["transcript"],
            "target_profession": "PROF_CS",
            "default_max_sks": 24,
            "simulated_failures": [
                {"course_code": "EF234303", "mode": "fail"},
            ],
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    # Failing Jaringan Komputer (EF234303) must block its exact 8 downstream courses (per Peta Studi)
    blocked_codes = {b["blocked_course_code"] for b in data["blocked_courses"]}
    assert blocked_codes == {
        "EF234401",
        "EF234502",
        "EF234506",
        "EF234507",
        "EF234604",
        "EF234606",
        "EF234625",
        "EF234705",
    }
    assert len(data["baseline_vs_revised_diff"]) >= 1


def test_readiness_compare_and_differentiation(client: TestClient) -> None:
    catalog = client.get("/api/v1/catalog").json()
    budi = next(p for p in catalog["presets"] if p["id"] == "STU_BUDI")

    resp = client.post(
        "/api/v1/readiness/compare",
        json={
            "transcript": budi["transcript"],
            "current_semester": budi["current_semester"],
            "skill_threshold": "B",
        },
    )
    assert resp.status_code == 200
    data = resp.json()
    assert len(data["professions"]) == 8
    assert len(data["pairwise_course_diff_matrix"]) == 28
    for pair in data["pairwise_course_diff_matrix"]:
        assert pair["symmetric_diff_count"] >= 3
        assert pair["meets_target"] is True


def test_topic_explore_and_course_graph(client: TestClient) -> None:
    topic_resp = client.get("/api/v1/topics/ICV/explore")
    assert topic_resp.status_code == 200
    tdata = topic_resp.json()
    assert tdata["topic"]["id"] == "ICV"
    assert len(tdata["courses"]) >= 5
    assert len(tdata["skills"]) >= 2

    graph_resp = client.get("/api/v1/courses/EF234619/graph?profession_id=PROF_DS")
    assert graph_resp.status_code == 200
    gdata = graph_resp.json()
    assert gdata["course_code"] == "EF234619"
    node_types = {n["node_type"] for n in gdata["nodes"]}
    assert {"target_course", "prereq", "skill", "profession"}.issubset(node_types)
    assert all(e["provenance"] for e in gdata["edges"])

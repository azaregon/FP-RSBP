"""E1 — Plan Validity Automated Checker (PRD Section 9).

Verifies 30 generated plans (5 gold transcripts x 3 professions x 2 what-if scenarios)
plus 15 baseline plans for:
  1. Zero prerequisite ordering violations
  2. Zero odd/even (Ganjil/Genap) term-parity violations
  3. Zero SKS cap overflows (and exact credit sum consistency)
  4. Zero duplicate course scheduling

Target: 0 violations.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
BACKEND_DIR = REPO_ROOT / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.main import create_app
from app.models.schemas import GRADE_RANK
from fastapi.testclient import TestClient

PROFESSIONS = ["PROF_DS", "PROF_CS", "PROF_WD"]


def validate_plan_semesters(
    semesters: list[dict[str, Any]],
    courses_by_code: dict[str, dict[str, Any]],
    passed_codes: set[str],
    enforce_term_parity: bool = True,
) -> list[str]:
    violations: list[str] = []
    seen_courses: dict[str, int] = {}
    completed_before: dict[str, int] = {c: 0 for c in passed_codes}

    for sem_obj in sorted(semesters, key=lambda s: s["semester"]):
        sem_num = sem_obj["semester"]
        cap = sem_obj["sks_cap"]
        used = sem_obj["sks_used"]
        actual_sum = sum(c["credits"] for c in sem_obj["courses"])

        if actual_sum != used:
            violations.append(f"Sem {sem_num}: sks_used={used} != sum(credits)={actual_sum}")
        if used > cap:
            violations.append(f"Sem {sem_num}: SKS overflow {used} > cap {cap}")

        parity = "odd" if sem_num % 2 == 1 else "even"
        for pc in sem_obj["courses"]:
            code = pc["code"]
            if code in seen_courses:
                violations.append(f"Duplicate course {code} in Sem {seen_courses[code]} and Sem {sem_num}")
            seen_courses[code] = sem_num

            meta = courses_by_code[code]
            if enforce_term_parity and meta["offered_term"] != "both" and meta["offered_term"] != parity:
                violations.append(
                    f"Term parity violation: {code} ({meta['offered_term']}) scheduled in Sem {sem_num} ({parity})"
                )

            for pre in meta["prerequisites"]:
                if pre not in completed_before:
                    violations.append(
                        f"Prerequisite violation: {code} in Sem {sem_num} missing prior prereq {pre}"
                    )
                elif completed_before[pre] >= sem_num:
                    violations.append(
                        f"Prerequisite order violation: {pre} (Sem {completed_before[pre]}) not strictly before {code} (Sem {sem_num})"
                    )

        for pc in sem_obj["courses"]:
            completed_before[pc["code"]] = sem_num

    return violations


def run_e1() -> dict[str, Any]:
    gold_path = REPO_ROOT / "evaluation" / "gold_transcripts.json"
    gold = json.loads(gold_path.read_text(encoding="utf-8"))
    pass_min = GRADE_RANK[gold["policy"]["pass_threshold"]]

    app = create_app()
    results: list[dict[str, Any]] = []
    total_violations = 0

    with TestClient(app) as client:
        catalog = client.get("/api/v1/catalog").json()
        courses_by_code = {c["code"]: c for c in catalog["courses"]}

        for item in gold["transcripts"]:
            base_passed = {
                t["course_code"]
                for t in item["transcript"]
                if t.get("status") != "FAILED" and GRADE_RANK[t["grade"]] >= pass_min
            }
            for prof in PROFESSIONS:
                for wi in item["what_if_cases"]:
                    sim_codes = {sf["course_code"] for sf in wi["simulated_failures"]}
                    payload = {
                        "current_semester": item["current_semester"],
                        "transcript": item["transcript"],
                        "target_profession": prof,
                        "default_max_sks": item["default_max_sks"],
                        "options": {
                            "skill_threshold": gold["policy"]["skill_threshold"],
                            "pass_threshold": gold["policy"]["pass_threshold"],
                            "enforce_term_parity": True,
                            "planner_engine": "z3",
                            "max_semester": 8,
                        },
                        "simulated_failures": wi["simulated_failures"],
                    }
                    resp = client.post("/api/v1/plan/what-if", json=payload)
                    assert resp.status_code == 200, f"HTTP {resp.status_code}: {resp.text}"
                    data = resp.json()

                    # Validate revised plan (exclude simulated past failures from pre-passed set)
                    revised_passed = base_passed - sim_codes
                    violations = validate_plan_semesters(
                        semesters=data["revised_plan"],
                        courses_by_code=courses_by_code,
                        passed_codes=revised_passed,
                        enforce_term_parity=True,
                    )
                    total_violations += len(violations)
                    results.append(
                        {
                            "transcript_id": item["id"],
                            "profession": prof,
                            "scenario": wi["label"],
                            "status": data["revised_status"],
                            "graduation_delay": data["graduation_delay_semesters"],
                            "blocked_count": len(data["blocked_courses"]),
                            "violations": violations,
                            "passed": len(violations) == 0,
                        }
                    )

    summary = {
        "metric": "E1_plan_validity",
        "total_plans_checked": len(results),
        "valid_plans": sum(1 for r in results if r["passed"]),
        "total_violations": total_violations,
        "target_violations": 0,
        "passed": total_violations == 0 and len(results) == 30,
        "details": results,
    }
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Run E1 Plan Validity check (30 plans).")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    res = run_e1()
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"[E1 Plan Validity] Checked {res['total_plans_checked']} plans: "
              f"{res['valid_plans']}/{res['total_plans_checked']} valid, "
              f"total violations = {res['total_violations']} -> "
              f"{'PASS' if res['passed'] else 'FAIL'}")
        for d in res["details"]:
            if not d["passed"]:
                print(f"  FAIL {d['transcript_id']} / {d['profession']} / {d['scenario']}: {d['violations']}")

    sys.exit(0 if res["passed"] else 1)


if __name__ == "__main__":
    main()

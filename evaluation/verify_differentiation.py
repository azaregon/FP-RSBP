"""E2 — Profession Differentiation Automated Checker (PRD Section 9).

Computes pairwise symmetric difference of recommended electives for every
profession available in the active runtime catalog on identical Sem 3-4
transcripts. The canonical `v2/import/` dataset contains eight professions
and produces a 28-pair matrix; the retained legacy dataset is selected only
when `DATA_DIR` explicitly points to the root `import/` directory.

Target: >= 3 differing courses per pair.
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
from fastapi.testclient import TestClient


def run_e2() -> dict[str, Any]:
    gold_path = REPO_ROOT / "evaluation" / "gold_transcripts.json"
    gold = json.loads(gold_path.read_text(encoding="utf-8"))

    # Focus on Sem 3-4 transcripts per PRD E2 protocol
    sem34_transcripts = [t for t in gold["transcripts"] if t["current_semester"] in {3, 4}]
    app = create_app()
    cases: list[dict[str, Any]] = []
    min_diff = 999
    all_passed = True

    with TestClient(app) as client:
        for item in sem34_transcripts:
            resp = client.post(
                "/api/v1/readiness/compare",
                json={
                    "transcript": item["transcript"],
                    "current_semester": item["current_semester"],
                    "skill_threshold": gold["policy"]["skill_threshold"],
                    "pass_threshold": gold["policy"]["pass_threshold"],
                },
            )
            assert resp.status_code == 200, f"HTTP {resp.status_code}: {resp.text}"
            matrix = resp.json()["pairwise_course_diff_matrix"]
            for row in matrix:
                min_diff = min(min_diff, row["symmetric_diff_count"])
                if not row["meets_target"]:
                    all_passed = False
            cases.append(
                {
                    "transcript_id": item["id"],
                    "current_semester": item["current_semester"],
                    "pairwise_diffs": matrix,
                    "passed": all(r["meets_target"] for r in matrix),
                }
            )

    return {
        "metric": "E2_profession_differentiation",
        "transcripts_tested": len(cases),
        "min_pairwise_diff": min_diff if cases else 0,
        "target_min_diff": 3,
        "passed": all_passed and len(cases) > 0,
        "details": cases,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run E2 Profession Differentiation check.")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    res = run_e2()
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(
            f"[E2 Profession Differentiation] Tested {res['transcripts_tested']} Sem 3-4 transcripts, "
            f"min pairwise symmetric diff = {res['min_pairwise_diff']} (target >= 3) -> "
            f"{'PASS' if res['passed'] else 'FAIL'}"
        )
        for c in res["details"]:
            pairs = ", ".join(
                f"{p['profession_a_id']}/{p['profession_b_id']}={p['symmetric_diff_count']}"
                for p in c["pairwise_diffs"]
            )
            print(f"  - {c['transcript_id']}: {pairs}")

    sys.exit(0 if res["passed"] else 1)


if __name__ == "__main__":
    main()

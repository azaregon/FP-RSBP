"""E4 (Automated Structural Check) — Explanation Provenance Completeness (PRD Section 9).

Verifies that 100% of recommended courses across all 15 baseline plans
(5 gold transcripts x 3 professions) return:
  - Non-empty explanation summary
  - Non-empty `sources` provenance citations
  - Valid course graph subgraph with non-null provenance on every edge
  - For recommended electives, at least one `Course -> Skill -> Profession` provenance path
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

PROFESSIONS = ["PROF_DS", "PROF_CS", "PROF_WD"]


def run_e4_provenance() -> dict[str, Any]:
    gold_path = REPO_ROOT / "evaluation" / "gold_transcripts.json"
    gold = json.loads(gold_path.read_text(encoding="utf-8"))

    app = create_app()
    total_recommended = 0
    complete_provenance = 0
    failures: list[str] = []
    sample_paths: list[dict[str, Any]] = []
    seen_sample_keys: set[tuple[str, str]] = set()

    with TestClient(app) as client:
        for item in gold["transcripts"]:
            for prof in PROFESSIONS:
                resp = client.post(
                    "/api/v1/plan/generate",
                    json={
                        "current_semester": item["current_semester"],
                        "transcript": item["transcript"],
                        "target_profession": prof,
                        "default_max_sks": item["default_max_sks"],
                    },
                )
                assert resp.status_code == 200
                data = resp.json()
                explanations = data["explanations"]
                active = data["extended_plan"] or data["semesters"]

                for sem in active:
                    for pc in sem["courses"]:
                        if not pc["is_recommended_elective"]:
                            continue
                        total_recommended += 1
                        code = pc["code"]
                        exp = explanations.get(code)
                        if not exp:
                            failures.append(f"{item['id']}/{prof}/{code}: missing explanation")
                            continue

                        has_summary = bool(exp.get("summary", "").strip())
                        has_sources = len(exp.get("sources", [])) > 0
                        has_skill_path = any(
                            sp.get("profession_id") == prof and sp.get("teach_source") and sp.get("required_source")
                            for sp in exp.get("skill_paths", [])
                        )

                        g_resp = client.get(f"/api/v1/courses/{code}/graph?profession_id={prof}")
                        g_ok = (
                            g_resp.status_code == 200
                            and len(g_resp.json()["edges"]) > 0
                            and all(bool(e.get("provenance")) for e in g_resp.json()["edges"])
                        )

                        if has_summary and has_sources and has_skill_path and g_ok:
                            complete_provenance += 1
                            key = (code, prof)
                            if key not in seen_sample_keys and len(sample_paths) < 20:
                                seen_sample_keys.add(key)
                                sample_paths.append(
                                    {
                                        "course_code": code,
                                        "course_name": pc["name"],
                                        "profession": data["target_profession"]["name"],
                                        "utility_score": pc["utility_score"],
                                        "summary": exp["summary"],
                                        "sources": exp["sources"],
                                    }
                                )
                        else:
                            failures.append(
                                f"{item['id']}/{prof}/{code}: summary={has_summary}, sources={has_sources}, "
                                f"skill_path={has_skill_path}, graph={g_ok}"
                            )

    pct = round((complete_provenance / total_recommended) * 100.0, 2) if total_recommended else 0.0
    return {
        "metric": "E4_structural_provenance",
        "total_recommended_electives_checked": total_recommended,
        "complete_provenance_count": complete_provenance,
        "provenance_completeness_pct": pct,
        "target_pct": 100.0,
        "passed": pct == 100.0 and total_recommended > 0,
        "failures": failures,
        "sample_paths_for_advisor_review": sample_paths,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run E4 automated provenance completeness check.")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    res = run_e4_provenance()
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(
            f"[E4 Structural Provenance] {res['complete_provenance_count']}/"
            f"{res['total_recommended_electives_checked']} recommended electives "
            f"({res['provenance_completeness_pct']}%) have complete graph paths & sources -> "
            f"{'PASS' if res['passed'] else 'FAIL'}"
        )

    sys.exit(0 if res["passed"] else 1)


if __name__ == "__main__":
    main()

"""E3 — Skill Inference Accuracy Calculator (PRD Section 9).

Evaluates inferred `has_skill` output against 5 independently hand-labelled
gold transcripts in `evaluation/gold_transcripts.json`, reporting per-transcript,
macro, and micro Precision, Recall, and F1.

Target: Report Precision & Recall (internal target >= 0.85 each).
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


def _prf(tp: int, fp: int, fn: int) -> tuple[float, float, float]:
    prec = tp / (tp + fp) if (tp + fp) > 0 else 1.0
    rec = tp / (tp + fn) if (tp + fn) > 0 else 1.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) > 0 else 0.0
    return round(prec, 4), round(rec, 4), round(f1, 4)


def run_e3() -> dict[str, Any]:
    gold_path = REPO_ROOT / "evaluation" / "gold_transcripts.json"
    gold = json.loads(gold_path.read_text(encoding="utf-8"))

    app = create_app()
    per_transcript: list[dict[str, Any]] = []
    tot_tp = tot_fp = tot_fn = 0

    with TestClient(app) as client:
        for item in gold["transcripts"]:
            # Call plan/generate with target_profession=None to assess ALL catalog skills
            resp = client.post(
                "/api/v1/plan/generate",
                json={
                    "current_semester": item["current_semester"],
                    "transcript": item["transcript"],
                    "target_profession": None,
                    "target_topic": None,
                    "default_max_sks": item["default_max_sks"],
                    "options": {
                        "skill_threshold": gold["policy"]["skill_threshold"],
                        "pass_threshold": gold["policy"]["pass_threshold"],
                    },
                },
            )
            assert resp.status_code == 200, f"HTTP {resp.status_code}: {resp.text}"
            summary = resp.json()["skill_summary"]

            predicted = {s["skill_id"] for s in summary["mastered"]}
            predicted_weak = {s["skill_id"] for s in summary["weak"]}
            expected = set(item["expected_mastered_skills"])
            expected_weak = set(item["expected_weak_skills"])

            tp = len(predicted & expected)
            fp = len(predicted - expected)
            fn = len(expected - predicted)
            tot_tp += tp
            tot_fp += fp
            tot_fn += fn

            prec, rec, f1 = _prf(tp, fp, fn)
            per_transcript.append(
                {
                    "transcript_id": item["id"],
                    "name": item["name"],
                    "expected_mastered": sorted(expected),
                    "predicted_mastered": sorted(predicted),
                    "expected_weak": sorted(expected_weak),
                    "predicted_weak": sorted(predicted_weak),
                    "weak_exact_match": predicted_weak == expected_weak,
                    "tp": tp,
                    "fp": fp,
                    "fn": fn,
                    "precision": prec,
                    "recall": rec,
                    "f1": f1,
                }
            )

    micro_p, micro_r, micro_f1 = _prf(tot_tp, tot_fp, tot_fn)
    macro_p = round(sum(x["precision"] for x in per_transcript) / len(per_transcript), 4)
    macro_r = round(sum(x["recall"] for x in per_transcript) / len(per_transcript), 4)
    macro_f1 = round(sum(x["f1"] for x in per_transcript) / len(per_transcript), 4)

    return {
        "metric": "E3_skill_inference_accuracy",
        "transcripts_evaluated": len(per_transcript),
        "micro_precision": micro_p,
        "micro_recall": micro_r,
        "micro_f1": micro_f1,
        "macro_precision": macro_p,
        "macro_recall": macro_r,
        "macro_f1": macro_f1,
        "target_threshold": 0.85,
        "passed": micro_p >= 0.85 and micro_r >= 0.85,
        "details": per_transcript,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run E3 Skill Inference Accuracy evaluation.")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    res = run_e3()
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(
            f"[E3 Skill Inference] {res['transcripts_evaluated']} gold transcripts | "
            f"Micro P={res['micro_precision']:.4f}, R={res['micro_recall']:.4f}, F1={res['micro_f1']:.4f} | "
            f"Macro P={res['macro_precision']:.4f}, R={res['macro_recall']:.4f} -> "
            f"{'PASS' if res['passed'] else 'FAIL'}"
        )
        for d in res["details"]:
            print(
                f"  - {d['transcript_id']}: P={d['precision']:.2f}, R={d['recall']:.2f}, "
                f"weak_match={d['weak_exact_match']}"
            )

    sys.exit(0 if res["passed"] else 1)


if __name__ == "__main__":
    main()

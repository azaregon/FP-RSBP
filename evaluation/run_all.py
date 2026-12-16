"""Master Evaluation Runner (E1-E4 Automated Suite -> evaluation/reports/)."""

from __future__ import annotations

import csv
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

EVAL_DIR = Path(__file__).resolve().parent
REPO_ROOT = EVAL_DIR.parent
os.environ.setdefault("DATA_DIR", str(REPO_ROOT / "v2" / "import"))
if str(EVAL_DIR) not in sys.path:
    sys.path.insert(0, str(EVAL_DIR))

ACTIVE_DATA_DIR = Path(os.environ["DATA_DIR"]).resolve()
DATASET_MANIFEST = ACTIVE_DATA_DIR.parent / "dataset_manifest.json"

from evaluate_inference import run_e3
from verify_differentiation import run_e2
from verify_provenance import run_e4_provenance
from verify_validity import run_e1


def active_dataset_metadata() -> dict[str, str | int]:
    with (ACTIVE_DATA_DIR / "professions.csv").open("r", encoding="utf-8-sig", newline="") as f:
        profession_count = sum(1 for _ in csv.DictReader(f))

    if DATASET_MANIFEST.exists():
        manifest = json.loads(DATASET_MANIFEST.read_text(encoding="utf-8"))
        version = str(manifest["dataset_version"])
        status = str(manifest["status"])
    else:
        version = "legacy/custom"
        status = "compatibility"

    return {
        "version": version,
        "status": status,
        "path": str(ACTIVE_DATA_DIR),
        "profession_count": profession_count,
    }


def generate_markdown_report(e1: dict, e2: dict, e3: dict, e4: dict) -> str:
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    dataset = active_dataset_metadata()
    profession_count = int(dataset["profession_count"])
    pair_count = profession_count * (profession_count - 1) // 2
    lines = [
        "# Study Path Planner — Automated Evaluation Report (E1–E4)",
        "",
        f"> **Generated:** {ts}",
        "> **Evaluation Owner:** Bara Semangat R. (`5025241144`) — Test Execution, Metric Validation & Result Refinement",
        "> **Implementation Owner:** Adrian Afzal Zaidana (`5025241151`) — Evaluation Tooling, API & UI",
        f"> **Active Dataset:** `{dataset['path']}` — {dataset['status']} {dataset['version']} dataset with {profession_count} professions",
        "",
        "## 1. Executive Summary",
        "",
        "| Metric | RQ | Protocol | Result | Target | Status |",
        "| :--- | :---: | :--- | :--- | :--- | :---: |",
        f"| **E1 — Plan Validity** | RQ2 | 30 plans (5 transcripts × 3 professions × 2 what-if) | **{e1['valid_plans']}/{e1['total_plans_checked']} valid ({e1['total_violations']} violations)** | `0` violations | {'**PASS**' if e1['passed'] else '**FAIL**'} |",
        f"| **E2 — Profession Differentiation** | RQ2 | Pairwise symmetric diff on Sem 3–4 transcripts | **Min diff = {e2['min_pairwise_diff']} courses** | `>= 3` courses | {'**PASS**' if e2['passed'] else '**FAIL**'} |",
        f"| **E3 — Skill Inference Accuracy** | RQ1 | 5 hand-labelled gold transcripts (`gold_transcripts.json`) | **Micro P={e3['micro_precision']:.4f}, R={e3['micro_recall']:.4f}, F1={e3['micro_f1']:.4f}** | `>= 0.85` | {'**PASS**' if e3['passed'] else '**FAIL**'} |",
        f"| **E4 — Structural Provenance** | RQ3 | All recommended electives across 15 baseline plans | **{e4['complete_provenance_count']}/{e4['total_recommended_electives_checked']} ({e4['provenance_completeness_pct']}%)** | `100%` | {'**PASS**' if e4['passed'] else '**FAIL**'} |",
        "| **E4 — Advisor Path Validity** | RQ3 | Academic advisor / reviewer rates `>= 20` paths | *Pending human review (`advisor_path_rubric.md`)* | `>= 80%` valid | *Pending Execution* |",
        "| **E5 — Student Usefulness** | RQ3 | 5–10 volunteer Informatics students (1–5 Likert, zero PII) | *Pending human study (`student_survey_form.md`)* | Median `>= 4.0` | *Pending Execution* |",
        "",
        "---",
        "",
        "## 2. E1 — Plan Validity Breakdown (30 Generated Plans)",
        "",
        f"- **Total plans verified:** {e1['total_plans_checked']}",
        f"- **Constraint checks enforced:** Prerequisite DAG strict ordering (`sem[pre] < sem[course]`), Ganjil/Genap odd/even offering parity, per-semester SKS cap enforcement, exact credit summation, and zero duplicate scheduling.",
        f"- **Violations found:** `{e1['total_violations']}`",
        "",
        "| Transcript | Profession | What-If Scenario | Revised Status | Blocked Courses | Grad Delay | Violations |",
        "| :--- | :---: | :--- | :---: | :---: | :---: | :---: |",
    ]

    for row in e1["details"]:
        lines.append(
            f"| `{row['transcript_id']}` | `{row['profession']}` | `{row['scenario']}` | "
            f"`{row['status']}` | {row['blocked_count']} | +{row['graduation_delay']} sem | {len(row['violations'])} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 3. E2 — Profession Differentiation Matrix (Sem 3–4 Transcripts)",
            "",
            f"> `E2` compares every profession in the active dataset ({profession_count} professions; {pair_count} pairs).",
            "",
            "| Transcript | Pair | Unique to Track A | Unique to Track B | Symmetric Diff | Target (`>= 3`) |",
            "| :--- | :--- | :--- | :--- | :---: | :---: |",
        ]
    )
    for case in e2["details"]:
        for pair in case["pairwise_diffs"]:
            lines.append(
                f"| `{case['transcript_id']}` | {pair['profession_a_name']} vs {pair['profession_b_name']} | "
                f"`{', '.join(pair['only_in_a'])}` | `{', '.join(pair['only_in_b'])}` | "
                f"**{pair['symmetric_diff_count']}** | {'PASS' if pair['meets_target'] else 'FAIL'} |"
            )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 4. E3 — Skill Inference Accuracy (`gold_transcripts.json`)",
            "",
            "| Transcript | TP | FP | FN | Precision | Recall | F1 | Weak-Skill Exact Match |",
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ]
    )
    for row in e3["details"]:
        lines.append(
            f"| `{row['transcript_id']}` | {row['tp']} | {row['fp']} | {row['fn']} | "
            f"{row['precision']:.4f} | {row['recall']:.4f} | {row['f1']:.4f} | "
            f"{'YES' if row['weak_exact_match'] else 'NO'} |"
        )

    lines.extend(
        [
            "",
            f"- **Micro-averaged:** Precision = `{e3['micro_precision']:.4f}`, Recall = `{e3['micro_recall']:.4f}`, F1 = `{e3['micro_f1']:.4f}`",
            f"- **Macro-averaged:** Precision = `{e3['macro_precision']:.4f}`, Recall = `{e3['macro_recall']:.4f}`, F1 = `{e3['macro_f1']:.4f}`",
            "",
            "---",
            "",
            "## 5. E4 — Automated Structural Provenance Verification",
            "",
            f"- Checked **{e4['total_recommended_electives_checked']}** recommended elective placements across 15 baseline plans.",
            f"- **{e4['complete_provenance_count']}/{e4['total_recommended_electives_checked']} ({e4['provenance_completeness_pct']}%)** returned non-empty summaries, RPS/ESCO/job-posting `sources`, and full interactive graph subgraphs.",
            "",
            "### Sample Provenance Paths Extracted for Advisor Review",
            "",
            "| Course | Profession | Utility | Summary | Sources |",
            "| :--- | :--- | :---: | :--- | :--- |",
        ]
    )
    for sp in e4["sample_paths_for_advisor_review"]:
        src_str = "; ".join(sp["sources"][:3])
        lines.append(
            f"| `{sp['course_code']}` {sp['course_name']} | {sp['profession']} | "
            f"{sp['utility_score']:.2f} | {sp['summary']} | {src_str} |"
        )

    return "\n".join(lines) + "\n"


def main() -> None:
    reports_dir = EVAL_DIR / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    e1 = run_e1()
    e2 = run_e2()
    e3 = run_e3()
    e4 = run_e4_provenance()

    bundle = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "dataset": active_dataset_metadata(),
        "E1": e1,
        "E2": e2,
        "E3": e3,
        "E4_automated": e4,
        "all_automated_passed": all([e1["passed"], e2["passed"], e3["passed"], e4["passed"]]),
    }

    (reports_dir / "evaluation_results.json").write_text(
        json.dumps(bundle, indent=2), encoding="utf-8"
    )
    md = generate_markdown_report(e1, e2, e3, e4)
    (reports_dir / "evaluation_report.md").write_text(md, encoding="utf-8")

    print("=== Study Path Planner Evaluation Summary (E1–E4) ===")
    print(f"E1 Plan Validity:            {e1['valid_plans']}/{e1['total_plans_checked']} valid, {e1['total_violations']} violations -> {'PASS' if e1['passed'] else 'FAIL'}")
    print(f"E2 Profession Diff:          min pairwise diff = {e2['min_pairwise_diff']} (target >= 3) -> {'PASS' if e2['passed'] else 'FAIL'}")
    print(f"E3 Skill Inference:          Micro P={e3['micro_precision']:.4f}, R={e3['micro_recall']:.4f}, F1={e3['micro_f1']:.4f} -> {'PASS' if e3['passed'] else 'FAIL'}")
    print(f"E4 Structural Provenance:    {e4['complete_provenance_count']}/{e4['total_recommended_electives_checked']} ({e4['provenance_completeness_pct']}%) -> {'PASS' if e4['passed'] else 'FAIL'}")
    print(f"Saved report to: {reports_dir / 'evaluation_report.md'}")

    sys.exit(0 if bundle["all_automated_passed"] else 1)


if __name__ == "__main__":
    main()

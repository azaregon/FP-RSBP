"""Generate reproducible live Input -> Processing -> Output case study evidence.

Executes the LIVE Layer 2 HybridReasoningEngine (SymPy CNF + Prolog FOL +
Neo4j/DAG + Z3 MaxSMT & Unsat Core) on 3 representative ITS Informatics
scenarios and writes `evaluation/reports/case_study_evidence.md` for
Final Project Report Section 4 (Implementation) & Section 5 (Evaluation).
"""

from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
BACKEND_DIR = REPO_ROOT / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.main import create_app
from fastapi.testclient import TestClient


def main() -> None:
    app = create_app()
    reports_dir = REPO_ROOT / "evaluation" / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)

    lines: list[str] = [
        "# Study Path Planner — Live Input → Processing → Output Case Study Evidence",
        "",
        f"> **Generated:** {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
        "> **Engine Mode:** `REASONING_MODE=live` (`HybridReasoningEngine`: SymPy CNF + Prolog FOL + Z3 MaxSMT & Unsat Core)",
        "",
    ]

    with TestClient(app) as client:
        catalog = client.get("/api/v1/catalog").json()
        rani = next(p for p in catalog["presets"] if p["id"] == "STU_RANI")
        budi = next(p for p in catalog["presets"] if p["id"] == "STU_BUDI")

        # ------------------------------------------------------------------
        # Case Study 1: Rani (Sem 3, Data Scientist, Failed EF234103)
        # ------------------------------------------------------------------
        c1 = client.post(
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
        ).json()

        course_name_by_code = {c["code"]: c["name"] for c in catalog["courses"]}
        rani_failed = [t for t in rani["transcript"] if t.get("status") == "FAILED"]
        rani_passed = [t for t in rani["transcript"] if t.get("status") != "FAILED"]
        rani_passed_txt = ", ".join(
            f"{t['course_code']} {course_name_by_code.get(t['course_code'], '')} ({t['grade']})"
            for t in rani_passed
        )
        rani_failed_txt = ", ".join(
            f"{t['course_code']} {course_name_by_code.get(t['course_code'], '')} ({t['grade']})"
            for t in rani_failed
        )

        lines.extend([
            "## Case Study 1 — Rani (Semester 3 · Target: Data Scientist · Failed `EF234103 Aljabar Linier`)",
            "",
            "### 1. Input",
            f"- **Current semester:** `3` | **Target:** `Data Scientist (PROF_DS)` | **Max SKS:** `24` | **Term parity:** `Ganjil/Genap enforced`",
            f"- **Transcript:** `{len(rani['transcript'])}` courses — passed {len(rani_passed)} courses ({rani_passed_txt}) and **failed `{rani_failed_txt}`**.",
            "",
            "### 2. Symbolic Processing Trace",
            f"- **Provider:** `{c1['reasoning_trace']['provider']}`",
            f"- **Solve time:** `{c1['reasoning_trace']['solve_time_ms']} ms`",
            f"- **Prolog `has_skill` (Holds):** {', '.join(s['display_name'] for s in c1['skill_summary']['mastered'])}",
            f"- **Prolog `gap` (Missing):** {', '.join(s['display_name'] for s in c1['skill_summary']['missing'])}",
            f"- **Prolog `blocked` (Downstream of `EF234103`):** {', '.join(b['blocked_course_code'] + ' ' + b['blocked_course_name'] for b in c1['blocked_courses'])}",
            f"- **Sample SymPy CNF Clauses:** `{' ; '.join(c1['reasoning_trace']['sympy_cnf_clauses'][:4])}`",
        ])

        if c1.get("unsat_diagnostics"):
            u = c1["unsat_diagnostics"]
            lines.append(f"- **Z3 Genuine `unsat_core()` within Sem 8:** `{', '.join(u['unsat_core_ids'])}`")

        lines.extend([
            "",
            "### 3. Output Schedule & Key Explanations",
            f"- **Status:** `{c1['status']}` | **Readiness:** `{c1['skill_summary']['readiness_pct']}% → {c1['skill_summary']['projected_readiness_pct']}%`",
            "",
            "| Semester | Term | SKS | Key Courses Scheduled |",
            "| :---: | :---: | :---: | :--- |",
        ])
        for sem in (c1.get("extended_plan") or c1["semesters"]):
            c_list = ", ".join(
                f"`{pc['code']}` {pc['name']}"
                + (" *(Retake)*" if pc["is_retake"] else "")
                + (" *(Rec. Elective)*" if pc["is_recommended_elective"] else "")
                for pc in sem["courses"]
            )
            lines.append(f"| Sem {sem['semester']} | {sem['term_label']} | {sem['sks_used']}/{sem['sks_cap']} | {c_list} |")

        ml_exp = c1["explanations"].get("EF234406", {})
        ds_exp = c1["explanations"].get("EF234518", {})
        lines.extend([
            "",
            f"- **Explanation (`EF234406 Pembelajaran Mesin`):** {ml_exp.get('summary', '')}",
            f"- **Explanation (`EF234518 Penambangan Data`):** {ds_exp.get('summary', '')}",
            "",
            "---",
            "",
        ])

        # ------------------------------------------------------------------
        # Case Study 2: Dual-Grade Boundary (Grade C/BC Weak Skills vs >= B)
        # ------------------------------------------------------------------
        c2 = client.post(
            "/api/v1/plan/generate",
            json={
                "current_semester": 2,
                "transcript": [
                    {"course_code": "EF234101", "grade": "C", "semester": 1},
                    {"course_code": "EF234201", "grade": "BC", "semester": 2},
                    {"course_code": "EF234103", "grade": "B", "semester": 1},
                ],
                "target_profession": "PROF_DS",
                "default_max_sks": 24,
            },
        ).json()
        active2 = c2.get("extended_plan") or c2["semesters"]
        sem_map2 = {pc["code"]: s["semester"] for s in active2 for pc in s["courses"]}
        lines.extend([
            "## Case Study 2 — Dual-Grade Boundary (`C`/`BC` Weak Skills vs. `>= B` Mastery)",
            "",
            "### 1. Input",
            "- **Current semester:** `2` | **Transcript:** `EF234101 (C)`, `EF234201 (BC)`, `EF234103 (B)` | **Policy:** `pass_threshold = C`, `skill_threshold = B`",
            "",
            "### 2. Processing & Output",
            f"- **Mastered skills (`has_skill`, >= B):** {', '.join(s['display_name'] for s in c2['skill_summary']['mastered'])}",
            f"- **Weak/reviewable skills (`weak_skill`, C–BC):** {', '.join(s['display_name'] + ' (' + s['grade'] + ')' for s in c2['skill_summary']['weak'])}",
            f"- **No forced retake:** `EF234101` in schedule = `{ 'EF234101' in sem_map2 }`; `EF234201` in schedule = `{ 'EF234201' in sem_map2 }`",
            f"- **Downstream unlocked:** `EF234302 {course_name_by_code.get('EF234302', '')}` scheduled in `Semester {sem_map2.get('EF234302')}` and `EK234201 {course_name_by_code.get('EK234201', '')}` in `Semester {sem_map2.get('EK234201')}`.",
            "",
            "---",
            "",
        ])

        # ------------------------------------------------------------------
        # Case Study 3: What-If Failure Simulation (Budi Fails EF234303 Jaringan Komputer)
        # ------------------------------------------------------------------
        c3 = client.post(
            "/api/v1/plan/what-if",
            json={
                "current_semester": budi["current_semester"],
                "transcript": budi["transcript"],
                "target_profession": "PROF_CS",
                "default_max_sks": 24,
                "simulated_failures": [{"course_code": "EF234303", "mode": "fail"}],
            },
        ).json()
        budi_passed_txt = ", ".join(
            f"`{t['course_code']} {course_name_by_code.get(t['course_code'], '')}`"
            for t in budi["transcript"]
        )
        lines.extend([
            "## Case Study 3 — What-If Failure Cascade (Budi · Cybersecurity Analyst · Simulated Fail `EF234303 Jaringan Komputer`)",
            "",
            "### 1. Input",
            f"- **Baseline persona:** `Budi (Sem 4, PROF_CS)` — passed {budi_passed_txt}.",
            "- **What-If event:** `EF234303 Jaringan Komputer` toggled to `fail`.",
            "",
            "### 2. Processing & Output",
            f"- **Solve time:** `{c3['reasoning_trace']['solve_time_ms']} ms` | **Blocked downstream courses:** `{len(c3['blocked_courses'])}`",
            f"- **Graduation impact:** `Baseline Sem {c3['baseline_graduation_semester']} → Revised Sem {c3['revised_graduation_semester']} (+{c3['graduation_delay_semesters']} sem)`",
            f"- **Blocked causal chains (top 5):**",
        ])
        for bc in c3["blocked_courses"][:5]:
            lines.append(f"  - `{' → '.join(bc['dependency_chain'])}` ({bc['blocked_course_name']}, depth {bc['chain_depth']})")
        lines.extend([
            "",
            "| Course | Baseline | Revised | Change |",
            "| :--- | :---: | :---: | :---: |",
        ])
        for d in c3["baseline_vs_revised_diff"][:10]:
            b_s = f"Sem {d['baseline_semester']}" if d["baseline_semester"] else "—"
            r_s = f"Sem {d['revised_semester']}" if d["revised_semester"] else "Dropped"
            lines.append(f"| `{d['course_code']}` {d['course_name']} | {b_s} | {r_s} | `{d['change_type']}` |")

    out_path = reports_dir / "case_study_evidence.md"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated live case study evidence at: {out_path}")


if __name__ == "__main__":
    main()

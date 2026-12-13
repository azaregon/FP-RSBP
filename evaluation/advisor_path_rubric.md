# E4 — Academic Advisor / Domain Reviewer Path Validity Rubric

> **Course:** Knowledge-Based Engineering / RSBP — Class D (Informatics ITS)
> **Evaluation Objective:** Verify that graph-based recommendation explanations (`[Prereq Chain] -> [Course] --TEACHES_SKILL--> [Skill] --REQUIRED_FOR--> [Profession]`) are academically accurate, grounded in official RPS & ESCO sources, and clear to students.
> **Pass Target:** `>= 80%` of sampled paths (`>= 16 / 20`) rated **Valid** (`Score >= 2 / 3` on both Accuracy & Logical Clarity).

---

## Reviewer Metadata

- **Reviewer Name / Role:** `___________________________` (e.g., Academic Advisor / Informatics Lecturer / Senior TA)
- **Date:** `___________________________`
- **System Version / Mode:** `Mock / Live` (circle one)

## Scoring Criteria (Per Explanation Path)

| Criterion | Score `0` (Invalid) | Score `1` (Partially Valid) | Score `2` (Valid) |
| :--- | :--- | :--- | :--- |
| **Curriculum & RPS Accuracy** | Prerequisite or course–skill link is factually wrong | Link is plausible but missing nuance/prereq | Accurate per ITS Informatics 2023 curriculum & RPS |
| **Career Relevance (ESCO / Job Market)** | Skill does not match target profession | Tangentially relevant | Clearly required for target profession |
| **Explanation Clarity** | Confusing or missing provenance | Understandable with effort | Clear, verifiable, and actionable for students |

A path is counted as **Valid** if **Curriculum Accuracy = 2**, **Career Relevance >= 1**, and **Clarity >= 1** (or binary `Valid = Yes`).

---

## 20 Sampled Explanation Paths for Review

| # | Target Profession | Recommended Course | Justification Path (Graph Provenance) | Accuracy (0–2) | Relevance (0–2) | Clarity (0–2) | Valid? (Y/N) | Notes |
| :-: | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :--- |
| 1 | Data Scientist | `EF234511` Ilmu Data | `EF234103 + EF234306 -> EF234406 -> EF234511 --TEACHES--> SK08 (Data Mining & Analytics) --REQ (essential)--> Data Scientist` | | | | | |
| 2 | Data Scientist | `EF234611` Deep Learning | `EF234406 (Pembelajaran Mesin) -> EF234611 --TEACHES--> SK07 (Deep Learning) --REQ (optional, w=0.80)--> Data Scientist` | | | | | |
| 3 | Data Scientist | `EF234706` Big Data | `EF234201 -> EF234404 (MBD) -> EF234706 --TEACHES--> SK09 (Big Data Processing) --REQ (optional, w=0.75)--> Data Scientist` | | | | | |
| 4 | Data Scientist | `EF234406` Pembelajaran Mesin | `EF234103 (Aljabar Linear) & EF234306 (KKA) -> EF234406 --TEACHES--> SK06 (Machine Learning) --REQ (essential, w=1.0)--> Data Scientist` | | | | | |
| 5 | Data Scientist | `EF234402` Probabilitas dan Statistik | `KM234201 -> EF234305 -> EF234402 --TEACHES--> SK04 (Probability & Statistics) --REQ (essential, w=1.0)--> Data Scientist` | | | | | |
| 6 | Data Scientist | `EF234103` Aljabar Linear *(Retake)* | Failed `EF234103 (E)` blocks `EF234406 -> {EF234511, EF234611}`; retake scheduled in next Odd term prior to `EF234406` | | | | | |
| 7 | Cybersecurity Analyst | `EF234604` Keamanan Jaringan | `EF234102 -> EF234202 -> EF234303 (Jarkom) -> EF234604 --TEACHES--> SK14 (Network Security) --REQ (essential, w=0.95)--> Cybersec` | | | | | |
| 8 | Cybersecurity Analyst | `EF234605` Keamanan Aplikasi | `EF234202 (SO) & EF234303 (Jarkom) -> EF234605 --TEACHES--> SK15 (Application Security) --REQ (essential, w=0.90)--> Cybersec` | | | | | |
| 9 | Cybersecurity Analyst | `EF234701` Forensik Digital | `EF234303 (Jarkom) -> EF234701 --TEACHES--> SK16 (Digital Forensics) --REQ (optional, w=0.85)--> Cybersec` | | | | | |
| 10 | Cybersecurity Analyst | `EF234502` Keamanan Informasi | `EF234303 (Jarkom) -> EF234502 --TEACHES--> SK13 (InfoSec Management) --REQ (essential, w=1.0)--> Cybersec` | | | | | |
| 11 | Cybersecurity Analyst | `EF234303` Jaringan Komputer *(What-If Fail)* | Failing `EF234303` transitively blocks `EF234502, EF234604, EF234605, EF234701` (4 security courses) | | | | | |
| 12 | Web Developer | `EF234606` Pemrograman Khusus Antarmuka | `EF234101 -> EF234301 (PWeb) -> EF234606 --TEACHES--> SK17 (Web Frontend Dev) --REQ (essential, w=1.0)--> Web Dev` | | | | | |
| 13 | Web Developer | `EF234613` Arsitektur Perangkat Lunak | `EF234201 -> EF234302 (PBO) -> EF234407 (PPL) -> EF234613 --TEACHES--> SK20 (Software Arch & Testing) --REQ (essential, w=0.85)--> Web Dev` | | | | | |
| 14 | Web Developer | `EF234614` Kualitas Perangkat Lunak | `EF234302 -> EF234407 (PPL) -> EF234614 --TEACHES--> SK20 (Software Arch & Testing) --REQ (essential, w=0.85)--> Web Dev` | | | | | |
| 15 | Web Developer | `EF234501` Pemrograman Berbasis Kerangka Kerja | `EF234101 -> EF234301 (PWeb) -> EF234501 --TEACHES--> SK18 (Web Backend Frameworks) --REQ (essential, w=1.0)--> Web Dev` | | | | | |
| 16 | Web Developer | `EF234602` Interaksi Manusia dan Komputer | `EF234201 -> EF234302 (PBO) -> EF234602 --TEACHES--> SK21 (UI/UX Design) --REQ (optional, w=0.80)--> Web Dev` | | | | | |
| 17 | All Professions | `EF234404` Manajemen Basis Data | `EF234101 -> EF234201 -> EF234404 --TEACHES--> SK05 (SQL & DB Design) --REQ--> DS (0.90) & Web Dev (0.95)` | | | | | |
| 18 | Dual Grade Policy | `EF234101` Dasar Pemrograman *(Grade C)* | Grade `C` unlocks `EF234201` (no forced retake), while flagging `SK01` as a Weak/Reviewable skill (`< B`) | | | | | |
| 19 | Capstone Chain | `EF234801` Tugas Akhir | `EF234615 (Kerja Praktik, Sem 6) -> EF234708 (Pra-TA, Sem 7) -> EF234801 (TA, Sem 8)`; failing KP delays graduation | | | | | |
| 20 | Infeasibility / Unsat | Low SKS Cap (12 SKS) Diagnostic | Identifies saturated semesters (`cap_sem_*`) and proposes actionable remediation (raise cap or extend horizon to Sem 10) | | | | | |

---

## Aggregate Result Summary (Fill After Review)

- **Total Valid Paths (`Y`):** `____ / 20` (`____%`)
- **Meets E4 Target (`>= 80%`):** `[ ] YES  [ ] NO`
- **Qualitative Feedback & Suggested Refinements:**
  - `...`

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
| 1 | Data Scientist | `EF234518` Penambangan Data | `EK234201 -> EF234406 -> EF234518 --TEACHES--> SK08 (data mining) --REQ (essential, w=0.95)--> Data Scientist` | | | | | |
| 2 | Data Scientist | `EF234619` Pemelajaran Mendalam | `EK234201 -> EF234406 (Pembelajaran Mesin) -> EF234619 --TEACHES--> SK07 (deep learning) --REQ (optional, w=0.80)--> Data Scientist` | | | | | |
| 3 | Data Scientist | `EF234712` Data Besar | `EF234104 -> EF234404 (Manajemen Basis Data) -> EF234712 --TEACHES--> SK09 (analyse big data) --REQ (optional, w=0.75)--> Data Scientist` | | | | | |
| 4 | Data Scientist | `EF234406` Pembelajaran Mesin | `EK234201 (Konsep Kecerdasan Artifisial) -> EF234406 --TEACHES--> SK06 (machine learning) --REQ (essential, w=1.0)--> Data Scientist` | | | | | |
| 5 | Data Scientist | `EF234402` Probabilitas dan Statistik | `SM234101 -> SM234201 -> EF234402 --TEACHES--> SK04 (statistics) --REQ (essential, w=1.0)--> Data Scientist` | | | | | |
| 6 | Data Scientist | `EF234103` Aljabar Linier *(Retake)* | Failed `EF234103 (E)` blocks only `EF234713 Komputasi Kuantum` (`EF234103 -> EF234713`); retake scheduled in the next Odd term; `EF234103` teaches SK03 (algebra), essential for Data Scientist | | | | | |
| 7 | Cybersecurity Analyst | `EF234606` Keamanan Jaringan | `EF234102 -> EF234203 -> EF234202 -> EF234303 (Jaringan Komputer) -> EF234606 --TEACHES--> SK14 (ICT network security risks) --REQ (essential, w=0.95)--> Cybersec` | | | | | |
| 8 | Cybersecurity Analyst | `EF234607` Keamanan Aplikasi | `EF234203 (Organisasi Komputer) & EF234202 (Sistem Operasi) -> EF234607 --TEACHES--> SK15 (web application security threats) --REQ (essential, w=0.90)--> Cybersec` | | | | | |
| 9 | Cybersecurity Analyst | `EF234705` Forensik Digital | `EF234401 (Pemrograman Jaringan) -> EF234705 --TEACHES--> SK16 (computer forensics) --REQ (optional, w=0.85)--> Cybersec` | | | | | |
| 10 | Cybersecurity Analyst | `EF234502` Keamanan Informasi | `EF234202 -> EF234203 -> EF234102; EF234202 -> EF234303 (Jaringan Komputer) -> EF234502 --TEACHES--> SK13 (cyber security) --REQ (essential, w=1.0)--> Cybersec` | | | | | |
| 11 | Cybersecurity Analyst | `EF234303` Jaringan Komputer *(What-If Fail)* | Failing `EF234303` transitively blocks 11 dependent courses: `EF234502, EF234506, EF234507, EF234508, EF234604, EF234606, EF234625, EF234703, EF234704, EF234715, EF234717` | | | | | |
| 12 | Web Developer | `EF234608` Pemrograman Berbasis Antarmuka | `EF234104 (Sistem Basis Data) -> EF234301 (Pemrograman Web) -> EF234608 --TEACHES--> SK17 (use markup languages) & SK18 (web programming) --REQ (essential, w=1.0)--> Web Dev` | | | | | |
| 13 | Web Developer | `ER234403` Arsitektur Perangkat Lunak | `EF234201 -> EF234302 (PBO) -> ER234301 (Perancangan Perangkat Lunak) -> ER234403 --TEACHES--> SK20 (software architecture models) --REQ (essential, w=0.85)--> Web Dev` | | | | | |
| 14 | Web Developer | `ER234503` Kualitas Perangkat Lunak | `EF234201 -> EF234302 -> ER234301 (Perancangan Perangkat Lunak) -> ER234503 --TEACHES--> SK30 (provide software testing documentation) --REQ (optional, w=0.80)--> Web Dev` | | | | | |
| 15 | Web Developer | `EF234501` Pemrograman Berbasis Kerangka Kerja | `EF234501 (no prerequisite edge per handbook) --TEACHES--> SK18 (web programming) --REQ (essential, w=1.0)--> Web Dev` | | | | | |
| 16 | Web Developer | `EF234602` Interaksi Manusia dan Komputer | `EF234201 -> EF234302 (PBO) -> ER234301 (Perancangan Perangkat Lunak) -> EF234602 --TEACHES--> SK21 (usability engineering) --REQ (optional, w=0.80)--> Web Dev` | | | | | |
| 17 | All Professions | `EF234404` Manajemen Basis Data | `EF234104 (Sistem Basis Data) -> EF234404 --TEACHES--> SK05 (SQL) --REQ--> DS (essential, 0.90) & Web Dev (essential, 0.95)` | | | | | |
| 18 | Dual Grade Policy | `EF234101` Dasar Pemrograman *(Grade C)* | Grade `C` unlocks `EF234201` (no forced retake), while flagging `SK01` as a Weak/Reviewable skill (`< B`) | | | | | |
| 19 | Administrative Gates & TA | `EF234603` Kerja Praktik / `EF234702` Proposal Tugas Akhir / `EF234801` Tugas Akhir | `EF234603` requires `min_semester=4`; `EF234702` requires `min_credits=120`; `EF234801` has no prerequisite edge in the 2023 curriculum (no automatic KP/PreTA -> TA cascade) | | | | | |
| 20 | Infeasibility / Unsat | Low SKS Cap (12 SKS) Diagnostic | Identifies saturated semesters (`cap_sem_*`) and proposes actionable remediation (raise cap or extend horizon to Sem 10) | | | | | |

---

## Aggregate Result Summary (Fill After Review)

- **Total Valid Paths (`Y`):** `____ / 20` (`____%`)
- **Meets E4 Target (`>= 80%`):** `[ ] YES  [ ] NO`
- **Qualitative Feedback & Suggested Refinements:**
  - `...`

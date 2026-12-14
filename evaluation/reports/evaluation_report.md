# Study Path Planner — Automated Evaluation Report (E1–E4)

> **Generated:** 2026-12-14 16:01 UTC
> **Owner:** Adrian Afzal Zaidana (`5025241151`) — Layer 3: API, UI & Evaluation
> **Dataset Baseline:** `azaregon/FP-RSBP/import/*.csv` (61 ITS Informatics courses, 38 ESCO skills, 8 professions)

## 1. Executive Summary

| Metric | RQ | Protocol | Result | Target | Status |
| :--- | :---: | :--- | :--- | :--- | :---: |
| **E1 — Plan Validity** | RQ2 | 30 plans (5 transcripts × 3 professions × 2 what-if) | **30/30 valid (0 violations)** | `0` violations | **PASS** |
| **E2 — Profession Differentiation** | RQ2 | Pairwise symmetric diff on Sem 3–4 transcripts | **Min diff = 6 courses** | `>= 3` courses | **PASS** |
| **E3 — Skill Inference Accuracy** | RQ1 | 5 hand-labelled gold transcripts (`gold_transcripts.json`) | **Micro P=1.0000, R=1.0000, F1=1.0000** | `>= 0.85` | **PASS** |
| **E4 — Structural Provenance** | RQ3 | All recommended electives across 15 baseline plans | **45/45 (100.0%)** | `100%` | **PASS** |
| **E4 — Advisor Path Validity** | RQ3 | Academic advisor / reviewer rates `>= 20` paths | *Pending human review (`advisor_path_rubric.md`)* | `>= 80%` valid | *Template Ready* |
| **E5 — Student Usefulness** | RQ3 | 5–10 volunteer Informatics students (1–5 Likert, zero PII) | *Pending human study (`student_survey_form.md`)* | Median `>= 4.0` | *Template Ready* |

---

## 2. E1 — Plan Validity Breakdown (30 Generated Plans)

- **Total plans verified:** 30
- **Constraint checks enforced:** Prerequisite DAG strict ordering (`sem[pre] < sem[course]`), Ganjil/Genap odd/even offering parity, per-semester SKS cap enforcement, exact credit summation, and zero duplicate scheduling.
- **Violations found:** `0`

| Transcript | Profession | What-If Scenario | Revised Status | Blocked Courses | Grad Delay | Violations |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| `GOLD_01_RANI_DS_FAIL` | `PROF_DS` | `fail_ef234406` | `extended` | 4 | +1 sem | 0 |
| `GOLD_01_RANI_DS_FAIL` | `PROF_DS` | `skip_ef234511` | `extended` | 0 | +0 sem | 0 |
| `GOLD_01_RANI_DS_FAIL` | `PROF_CS` | `fail_ef234406` | `extended` | 4 | +0 sem | 0 |
| `GOLD_01_RANI_DS_FAIL` | `PROF_CS` | `skip_ef234511` | `extended` | 0 | +0 sem | 0 |
| `GOLD_01_RANI_DS_FAIL` | `PROF_WD` | `fail_ef234406` | `extended` | 4 | +0 sem | 0 |
| `GOLD_01_RANI_DS_FAIL` | `PROF_WD` | `skip_ef234511` | `extended` | 0 | +0 sem | 0 |
| `GOLD_02_BUDI_CS` | `PROF_DS` | `fail_ef234303` | `extended` | 8 | +0 sem | 0 |
| `GOLD_02_BUDI_CS` | `PROF_DS` | `fail_ef234502` | `extended` | 0 | +0 sem | 0 |
| `GOLD_02_BUDI_CS` | `PROF_CS` | `fail_ef234303` | `extended` | 8 | +0 sem | 0 |
| `GOLD_02_BUDI_CS` | `PROF_CS` | `fail_ef234502` | `extended` | 0 | +0 sem | 0 |
| `GOLD_02_BUDI_CS` | `PROF_WD` | `fail_ef234303` | `extended` | 8 | +0 sem | 0 |
| `GOLD_02_BUDI_CS` | `PROF_WD` | `fail_ef234502` | `extended` | 0 | +0 sem | 0 |
| `GOLD_03_SARI_WD` | `PROF_DS` | `fail_ef234302` | `extended` | 7 | +0 sem | 0 |
| `GOLD_03_SARI_WD` | `PROF_DS` | `skip_ef234613` | `extended` | 0 | +0 sem | 0 |
| `GOLD_03_SARI_WD` | `PROF_CS` | `fail_ef234302` | `extended` | 7 | +0 sem | 0 |
| `GOLD_03_SARI_WD` | `PROF_CS` | `skip_ef234613` | `extended` | 0 | +0 sem | 0 |
| `GOLD_03_SARI_WD` | `PROF_WD` | `fail_ef234302` | `extended` | 7 | +0 sem | 0 |
| `GOLD_03_SARI_WD` | `PROF_WD` | `skip_ef234613` | `extended` | 0 | +0 sem | 0 |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | `PROF_DS` | `fail_ef234103` | `extended` | 6 | +0 sem | 0 |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | `PROF_DS` | `fail_ef234404` | `extended` | 5 | +0 sem | 0 |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | `PROF_CS` | `fail_ef234103` | `extended` | 6 | +0 sem | 0 |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | `PROF_CS` | `fail_ef234404` | `extended` | 5 | +0 sem | 0 |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | `PROF_WD` | `fail_ef234103` | `extended` | 6 | +0 sem | 0 |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | `PROF_WD` | `fail_ef234404` | `extended` | 5 | +0 sem | 0 |
| `GOLD_05_NADIA_ADV_SEM5` | `PROF_DS` | `fail_ef234615` | `extended` | 2 | +1 sem | 0 |
| `GOLD_05_NADIA_ADV_SEM5` | `PROF_DS` | `skip_ef234611` | `extended` | 0 | +0 sem | 0 |
| `GOLD_05_NADIA_ADV_SEM5` | `PROF_CS` | `fail_ef234615` | `extended` | 2 | +1 sem | 0 |
| `GOLD_05_NADIA_ADV_SEM5` | `PROF_CS` | `skip_ef234611` | `extended` | 0 | +0 sem | 0 |
| `GOLD_05_NADIA_ADV_SEM5` | `PROF_WD` | `fail_ef234615` | `extended` | 2 | +2 sem | 0 |
| `GOLD_05_NADIA_ADV_SEM5` | `PROF_WD` | `skip_ef234611` | `optimal` | 0 | +0 sem | 0 |

---

## 3. E2 — Profession Differentiation Matrix (Sem 3–4 Transcripts)

| Transcript | Pair | Unique to Track A | Unique to Track B | Symmetric Diff | Target (`>= 3`) |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `GOLD_01_RANI_DS_FAIL` | AI & Computer Vision Engineer vs Cybersecurity Analyst | `EF234510, EF234612, EF234702, EF234703` | `EF234604, EF234605, EF234701` | **7** | PASS |
| `GOLD_01_RANI_DS_FAIL` | AI & Computer Vision Engineer vs Data Scientist | `EF234510, EF234612, EF234702, EF234703` | `EF234511, EF234611, EF234706` | **7** | PASS |
| `GOLD_01_RANI_DS_FAIL` | AI & Computer Vision Engineer vs IT Governance & Systems Auditor | `EF234510, EF234612, EF234702, EF234703` | `EF234509, EF234609, EF234705` | **7** | PASS |
| `GOLD_01_RANI_DS_FAIL` | AI & Computer Vision Engineer vs Mobile Application Developer | `EF234510, EF234612, EF234702, EF234703` | `EF234601, EF234603, EF234707` | **7** | PASS |
| `GOLD_01_RANI_DS_FAIL` | AI & Computer Vision Engineer vs Network & Distributed Systems Engineer | `EF234510, EF234612, EF234702, EF234703` | `EF234506, EF234507, EF234610` | **7** | PASS |
| `GOLD_01_RANI_DS_FAIL` | AI & Computer Vision Engineer vs Simulation & Modeling Engineer | `EF234510, EF234612, EF234702, EF234703` | `EF234607, EF234608, EF234704` | **7** | PASS |
| `GOLD_01_RANI_DS_FAIL` | AI & Computer Vision Engineer vs Web Developer | `EF234510, EF234612, EF234702, EF234703` | `EF234606, EF234613, EF234614` | **7** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Cybersecurity Analyst vs Data Scientist | `EF234604, EF234605, EF234701` | `EF234511, EF234611, EF234706` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Cybersecurity Analyst vs IT Governance & Systems Auditor | `EF234604, EF234605, EF234701` | `EF234509, EF234609, EF234705` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Cybersecurity Analyst vs Mobile Application Developer | `EF234604, EF234605, EF234701` | `EF234601, EF234603, EF234707` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Cybersecurity Analyst vs Network & Distributed Systems Engineer | `EF234604, EF234605, EF234701` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Cybersecurity Analyst vs Simulation & Modeling Engineer | `EF234604, EF234605, EF234701` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Cybersecurity Analyst vs Web Developer | `EF234604, EF234605, EF234701` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Data Scientist vs IT Governance & Systems Auditor | `EF234511, EF234611, EF234706` | `EF234509, EF234609, EF234705` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Data Scientist vs Mobile Application Developer | `EF234511, EF234611, EF234706` | `EF234601, EF234603, EF234707` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Data Scientist vs Network & Distributed Systems Engineer | `EF234511, EF234611, EF234706` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Data Scientist vs Simulation & Modeling Engineer | `EF234511, EF234611, EF234706` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Data Scientist vs Web Developer | `EF234511, EF234611, EF234706` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | IT Governance & Systems Auditor vs Mobile Application Developer | `EF234509, EF234609, EF234705` | `EF234601, EF234603, EF234707` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | IT Governance & Systems Auditor vs Network & Distributed Systems Engineer | `EF234509, EF234609, EF234705` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | IT Governance & Systems Auditor vs Simulation & Modeling Engineer | `EF234509, EF234609, EF234705` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | IT Governance & Systems Auditor vs Web Developer | `EF234509, EF234609, EF234705` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Mobile Application Developer vs Network & Distributed Systems Engineer | `EF234601, EF234603, EF234707` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Mobile Application Developer vs Simulation & Modeling Engineer | `EF234601, EF234603, EF234707` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Mobile Application Developer vs Web Developer | `EF234601, EF234603, EF234707` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Network & Distributed Systems Engineer vs Simulation & Modeling Engineer | `EF234506, EF234507, EF234610` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Network & Distributed Systems Engineer vs Web Developer | `EF234506, EF234507, EF234610` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_01_RANI_DS_FAIL` | Simulation & Modeling Engineer vs Web Developer | `EF234607, EF234608, EF234704` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_02_BUDI_CS` | AI & Computer Vision Engineer vs Cybersecurity Analyst | `EF234510, EF234612, EF234702, EF234703` | `EF234604, EF234605, EF234701` | **7** | PASS |
| `GOLD_02_BUDI_CS` | AI & Computer Vision Engineer vs Data Scientist | `EF234510, EF234612, EF234702, EF234703` | `EF234511, EF234611, EF234706` | **7** | PASS |
| `GOLD_02_BUDI_CS` | AI & Computer Vision Engineer vs IT Governance & Systems Auditor | `EF234510, EF234612, EF234702, EF234703` | `EF234509, EF234609, EF234705` | **7** | PASS |
| `GOLD_02_BUDI_CS` | AI & Computer Vision Engineer vs Mobile Application Developer | `EF234510, EF234612, EF234702, EF234703` | `EF234601, EF234603, EF234707` | **7** | PASS |
| `GOLD_02_BUDI_CS` | AI & Computer Vision Engineer vs Network & Distributed Systems Engineer | `EF234510, EF234612, EF234702, EF234703` | `EF234506, EF234507, EF234610` | **7** | PASS |
| `GOLD_02_BUDI_CS` | AI & Computer Vision Engineer vs Simulation & Modeling Engineer | `EF234510, EF234612, EF234702, EF234703` | `EF234607, EF234608, EF234704` | **7** | PASS |
| `GOLD_02_BUDI_CS` | AI & Computer Vision Engineer vs Web Developer | `EF234510, EF234612, EF234702, EF234703` | `EF234606, EF234613, EF234614` | **7** | PASS |
| `GOLD_02_BUDI_CS` | Cybersecurity Analyst vs Data Scientist | `EF234604, EF234605, EF234701` | `EF234511, EF234611, EF234706` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Cybersecurity Analyst vs IT Governance & Systems Auditor | `EF234604, EF234605, EF234701` | `EF234509, EF234609, EF234705` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Cybersecurity Analyst vs Mobile Application Developer | `EF234604, EF234605, EF234701` | `EF234601, EF234603, EF234707` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Cybersecurity Analyst vs Network & Distributed Systems Engineer | `EF234604, EF234605, EF234701` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Cybersecurity Analyst vs Simulation & Modeling Engineer | `EF234604, EF234605, EF234701` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Cybersecurity Analyst vs Web Developer | `EF234604, EF234605, EF234701` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Data Scientist vs IT Governance & Systems Auditor | `EF234511, EF234611, EF234706` | `EF234509, EF234609, EF234705` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Data Scientist vs Mobile Application Developer | `EF234511, EF234611, EF234706` | `EF234601, EF234603, EF234707` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Data Scientist vs Network & Distributed Systems Engineer | `EF234511, EF234611, EF234706` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Data Scientist vs Simulation & Modeling Engineer | `EF234511, EF234611, EF234706` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Data Scientist vs Web Developer | `EF234511, EF234611, EF234706` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_02_BUDI_CS` | IT Governance & Systems Auditor vs Mobile Application Developer | `EF234509, EF234609, EF234705` | `EF234601, EF234603, EF234707` | **6** | PASS |
| `GOLD_02_BUDI_CS` | IT Governance & Systems Auditor vs Network & Distributed Systems Engineer | `EF234509, EF234609, EF234705` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_02_BUDI_CS` | IT Governance & Systems Auditor vs Simulation & Modeling Engineer | `EF234509, EF234609, EF234705` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_02_BUDI_CS` | IT Governance & Systems Auditor vs Web Developer | `EF234509, EF234609, EF234705` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Mobile Application Developer vs Network & Distributed Systems Engineer | `EF234601, EF234603, EF234707` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Mobile Application Developer vs Simulation & Modeling Engineer | `EF234601, EF234603, EF234707` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Mobile Application Developer vs Web Developer | `EF234601, EF234603, EF234707` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Network & Distributed Systems Engineer vs Simulation & Modeling Engineer | `EF234506, EF234507, EF234610` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Network & Distributed Systems Engineer vs Web Developer | `EF234506, EF234507, EF234610` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_02_BUDI_CS` | Simulation & Modeling Engineer vs Web Developer | `EF234607, EF234608, EF234704` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_03_SARI_WD` | AI & Computer Vision Engineer vs Cybersecurity Analyst | `EF234510, EF234612, EF234702, EF234703` | `EF234604, EF234605, EF234701` | **7** | PASS |
| `GOLD_03_SARI_WD` | AI & Computer Vision Engineer vs Data Scientist | `EF234510, EF234612, EF234702, EF234703` | `EF234511, EF234611, EF234706` | **7** | PASS |
| `GOLD_03_SARI_WD` | AI & Computer Vision Engineer vs IT Governance & Systems Auditor | `EF234510, EF234612, EF234702, EF234703` | `EF234509, EF234609, EF234705` | **7** | PASS |
| `GOLD_03_SARI_WD` | AI & Computer Vision Engineer vs Mobile Application Developer | `EF234510, EF234612, EF234702, EF234703` | `EF234601, EF234603, EF234707` | **7** | PASS |
| `GOLD_03_SARI_WD` | AI & Computer Vision Engineer vs Network & Distributed Systems Engineer | `EF234510, EF234612, EF234702, EF234703` | `EF234506, EF234507, EF234610` | **7** | PASS |
| `GOLD_03_SARI_WD` | AI & Computer Vision Engineer vs Simulation & Modeling Engineer | `EF234510, EF234612, EF234702, EF234703` | `EF234607, EF234608, EF234704` | **7** | PASS |
| `GOLD_03_SARI_WD` | AI & Computer Vision Engineer vs Web Developer | `EF234510, EF234612, EF234702, EF234703` | `EF234606, EF234613, EF234614` | **7** | PASS |
| `GOLD_03_SARI_WD` | Cybersecurity Analyst vs Data Scientist | `EF234604, EF234605, EF234701` | `EF234511, EF234611, EF234706` | **6** | PASS |
| `GOLD_03_SARI_WD` | Cybersecurity Analyst vs IT Governance & Systems Auditor | `EF234604, EF234605, EF234701` | `EF234509, EF234609, EF234705` | **6** | PASS |
| `GOLD_03_SARI_WD` | Cybersecurity Analyst vs Mobile Application Developer | `EF234604, EF234605, EF234701` | `EF234601, EF234603, EF234707` | **6** | PASS |
| `GOLD_03_SARI_WD` | Cybersecurity Analyst vs Network & Distributed Systems Engineer | `EF234604, EF234605, EF234701` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_03_SARI_WD` | Cybersecurity Analyst vs Simulation & Modeling Engineer | `EF234604, EF234605, EF234701` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_03_SARI_WD` | Cybersecurity Analyst vs Web Developer | `EF234604, EF234605, EF234701` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_03_SARI_WD` | Data Scientist vs IT Governance & Systems Auditor | `EF234511, EF234611, EF234706` | `EF234509, EF234609, EF234705` | **6** | PASS |
| `GOLD_03_SARI_WD` | Data Scientist vs Mobile Application Developer | `EF234511, EF234611, EF234706` | `EF234601, EF234603, EF234707` | **6** | PASS |
| `GOLD_03_SARI_WD` | Data Scientist vs Network & Distributed Systems Engineer | `EF234511, EF234611, EF234706` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_03_SARI_WD` | Data Scientist vs Simulation & Modeling Engineer | `EF234511, EF234611, EF234706` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_03_SARI_WD` | Data Scientist vs Web Developer | `EF234511, EF234611, EF234706` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_03_SARI_WD` | IT Governance & Systems Auditor vs Mobile Application Developer | `EF234509, EF234609, EF234705` | `EF234601, EF234603, EF234707` | **6** | PASS |
| `GOLD_03_SARI_WD` | IT Governance & Systems Auditor vs Network & Distributed Systems Engineer | `EF234509, EF234609, EF234705` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_03_SARI_WD` | IT Governance & Systems Auditor vs Simulation & Modeling Engineer | `EF234509, EF234609, EF234705` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_03_SARI_WD` | IT Governance & Systems Auditor vs Web Developer | `EF234509, EF234609, EF234705` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_03_SARI_WD` | Mobile Application Developer vs Network & Distributed Systems Engineer | `EF234601, EF234603, EF234707` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_03_SARI_WD` | Mobile Application Developer vs Simulation & Modeling Engineer | `EF234601, EF234603, EF234707` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_03_SARI_WD` | Mobile Application Developer vs Web Developer | `EF234601, EF234603, EF234707` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_03_SARI_WD` | Network & Distributed Systems Engineer vs Simulation & Modeling Engineer | `EF234506, EF234507, EF234610` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_03_SARI_WD` | Network & Distributed Systems Engineer vs Web Developer | `EF234506, EF234507, EF234610` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_03_SARI_WD` | Simulation & Modeling Engineer vs Web Developer | `EF234607, EF234608, EF234704` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | AI & Computer Vision Engineer vs Cybersecurity Analyst | `EF234510, EF234612, EF234702, EF234703` | `EF234604, EF234605, EF234701` | **7** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | AI & Computer Vision Engineer vs Data Scientist | `EF234510, EF234612, EF234702, EF234703` | `EF234511, EF234611, EF234706` | **7** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | AI & Computer Vision Engineer vs IT Governance & Systems Auditor | `EF234510, EF234612, EF234702, EF234703` | `EF234509, EF234609, EF234705` | **7** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | AI & Computer Vision Engineer vs Mobile Application Developer | `EF234510, EF234612, EF234702, EF234703` | `EF234601, EF234603, EF234707` | **7** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | AI & Computer Vision Engineer vs Network & Distributed Systems Engineer | `EF234510, EF234612, EF234702, EF234703` | `EF234506, EF234507, EF234610` | **7** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | AI & Computer Vision Engineer vs Simulation & Modeling Engineer | `EF234510, EF234612, EF234702, EF234703` | `EF234607, EF234608, EF234704` | **7** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | AI & Computer Vision Engineer vs Web Developer | `EF234510, EF234612, EF234702, EF234703` | `EF234606, EF234613, EF234614` | **7** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Cybersecurity Analyst vs Data Scientist | `EF234604, EF234605, EF234701` | `EF234511, EF234611, EF234706` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Cybersecurity Analyst vs IT Governance & Systems Auditor | `EF234604, EF234605, EF234701` | `EF234509, EF234609, EF234705` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Cybersecurity Analyst vs Mobile Application Developer | `EF234604, EF234605, EF234701` | `EF234601, EF234603, EF234707` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Cybersecurity Analyst vs Network & Distributed Systems Engineer | `EF234604, EF234605, EF234701` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Cybersecurity Analyst vs Simulation & Modeling Engineer | `EF234604, EF234605, EF234701` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Cybersecurity Analyst vs Web Developer | `EF234604, EF234605, EF234701` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Data Scientist vs IT Governance & Systems Auditor | `EF234511, EF234611, EF234706` | `EF234509, EF234609, EF234705` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Data Scientist vs Mobile Application Developer | `EF234511, EF234611, EF234706` | `EF234601, EF234603, EF234707` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Data Scientist vs Network & Distributed Systems Engineer | `EF234511, EF234611, EF234706` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Data Scientist vs Simulation & Modeling Engineer | `EF234511, EF234611, EF234706` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Data Scientist vs Web Developer | `EF234511, EF234611, EF234706` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | IT Governance & Systems Auditor vs Mobile Application Developer | `EF234509, EF234609, EF234705` | `EF234601, EF234603, EF234707` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | IT Governance & Systems Auditor vs Network & Distributed Systems Engineer | `EF234509, EF234609, EF234705` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | IT Governance & Systems Auditor vs Simulation & Modeling Engineer | `EF234509, EF234609, EF234705` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | IT Governance & Systems Auditor vs Web Developer | `EF234509, EF234609, EF234705` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Mobile Application Developer vs Network & Distributed Systems Engineer | `EF234601, EF234603, EF234707` | `EF234506, EF234507, EF234610` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Mobile Application Developer vs Simulation & Modeling Engineer | `EF234601, EF234603, EF234707` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Mobile Application Developer vs Web Developer | `EF234601, EF234603, EF234707` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Network & Distributed Systems Engineer vs Simulation & Modeling Engineer | `EF234506, EF234507, EF234610` | `EF234607, EF234608, EF234704` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Network & Distributed Systems Engineer vs Web Developer | `EF234506, EF234507, EF234610` | `EF234606, EF234613, EF234614` | **6** | PASS |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | Simulation & Modeling Engineer vs Web Developer | `EF234607, EF234608, EF234704` | `EF234606, EF234613, EF234614` | **6** | PASS |

---

## 4. E3 — Skill Inference Accuracy (`gold_transcripts.json`)

| Transcript | TP | FP | FN | Precision | Recall | F1 | Weak-Skill Exact Match |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `GOLD_01_RANI_DS_FAIL` | 4 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 | YES |
| `GOLD_02_BUDI_CS` | 4 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 | YES |
| `GOLD_03_SARI_WD` | 5 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 | YES |
| `GOLD_04_DIMAS_WEAK_BOUNDARY` | 2 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 | YES |
| `GOLD_05_NADIA_ADV_SEM5` | 11 | 0 | 0 | 1.0000 | 1.0000 | 1.0000 | YES |

- **Micro-averaged:** Precision = `1.0000`, Recall = `1.0000`, F1 = `1.0000`
- **Macro-averaged:** Precision = `1.0000`, Recall = `1.0000`, F1 = `1.0000`

---

## 5. E4 — Automated Structural Provenance Verification

- Checked **45** recommended elective placements across 15 baseline plans.
- **45/45 (100.0%)** returned non-empty summaries, RPS/ESCO/job-posting `sources`, and full interactive graph subgraphs.

### Sample Provenance Paths Extracted for Advisor Review

| Course | Profession | Utility | Summary | Sources |
| :--- | :--- | :---: | :--- | :--- |
| `EF234511` Ilmu Data | Data Scientist | 0.71 | Recommended elective for Data Scientist (utility 0.71): teaches Data Mining & Analytics with direct ESCO & Indonesian job-posting provenance. Waits until Semester 7 because prerequisite EF234103 (Aljabar Linear), retaken in Semester 5 was previously failed. | ITS Informatics Curriculum Handbook 2023; ITS Informatics Curriculum 2023 (Prerequisite Matrix); RPS EF234511 — Ilmu Data (Informatics ITS) |
| `EF234706` Big Data | Data Scientist | 0.56 | Recommended elective for Data Scientist (utility 0.56): teaches Big Data Processing with direct ESCO & Indonesian job-posting provenance. | ITS Informatics Curriculum Handbook 2023; ITS Informatics Curriculum 2023 (Prerequisite Matrix); RPS EF234706 — Big Data (Informatics ITS) |
| `EF234611` Deep Learning | Data Scientist | 0.60 | Recommended elective for Data Scientist (utility 0.60): teaches Deep Learning with direct ESCO & Indonesian job-posting provenance. Waits until Semester 8 because prerequisite EF234103 (Aljabar Linear), retaken in Semester 5 was previously failed. | ITS Informatics Curriculum Handbook 2023; ITS Informatics Curriculum 2023 (Prerequisite Matrix); RPS EF234611 — Deep Learning (Informatics ITS) |
| `EF234604` Keamanan Jaringan | Cybersecurity Analyst | 0.71 | Recommended elective for Cybersecurity Analyst (utility 0.71): teaches Network Security with direct ESCO & Indonesian job-posting provenance. | ITS Informatics Curriculum Handbook 2023; ITS Informatics Curriculum 2023 (Prerequisite Matrix); RPS EF234604 — Keamanan Jaringan (Informatics ITS) |
| `EF234605` Keamanan Aplikasi | Cybersecurity Analyst | 0.68 | Recommended elective for Cybersecurity Analyst (utility 0.68): teaches Application Security with direct ESCO & Indonesian job-posting provenance. | ITS Informatics Curriculum Handbook 2023; ITS Informatics Curriculum 2023 (Prerequisite Matrix); RPS EF234605 — Keamanan Aplikasi (Informatics ITS) |
| `EF234701` Forensik Digital | Cybersecurity Analyst | 0.64 | Recommended elective for Cybersecurity Analyst (utility 0.64): teaches Digital Forensics with direct ESCO & Indonesian job-posting provenance. | ITS Informatics Curriculum Handbook 2023; ITS Informatics Curriculum 2023 (Prerequisite Matrix); RPS EF234701 — Forensik Digital (Informatics ITS) |
| `EF234606` Pemrograman Khusus Antarmuka | Web Developer | 0.75 | Recommended elective for Web Developer (utility 0.75): teaches Web Frontend Development with direct ESCO & Indonesian job-posting provenance. | ITS Informatics Curriculum Handbook 2023; ITS Informatics Curriculum 2023 (Prerequisite Matrix); RPS EF234606 — Pemrograman Khusus Antarmuka (Informatics ITS) |
| `EF234613` Arsitektur Perangkat Lunak | Web Developer | 0.64 | Recommended elective for Web Developer (utility 0.64): teaches Software Architecture & Testing with direct ESCO & Indonesian job-posting provenance. | ITS Informatics Curriculum Handbook 2023; ITS Informatics Curriculum 2023 (Prerequisite Matrix); RPS EF234613 — Arsitektur Perangkat Lunak (Informatics ITS) |
| `EF234614` Kualitas Perangkat Lunak | Web Developer | 0.64 | Recommended elective for Web Developer (utility 0.64): teaches Software Architecture & Testing with direct ESCO & Indonesian job-posting provenance. | ITS Informatics Curriculum Handbook 2023; ITS Informatics Curriculum 2023 (Prerequisite Matrix); RPS EF234614 — Kualitas Perangkat Lunak (Informatics ITS) |

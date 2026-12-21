# Final Project Report: Study Path Planner
## A Hybrid Knowledge-Based Academic Planning System for ITS Informatics

> **Course:** Knowledge-Based Engineering / Rekayasa Sistem Berbasis Pengetahuan (KBE / RSBP) — Class D  
> **Department:** Department of Informatics, Institut Teknologi Sepuluh Nopember (ITS)  
> **Repository:** [`https://github.com/azaregon/FP-RSBP`](https://github.com/azaregon/FP-RSBP)  
> **Team Members:**  
> - **Ananda Aryasatya Z. A.** (`5025241142`) — Layer 1 Lead Builder: Knowledge Acquisition, OWL Ontology, SPARQL Validation & Neo4j Knowledge Base  
> - **Adrian Afzal Zaidana** (`5025241151`) — Layer 2–3 Lead Builder: Hybrid Reasoning, Shared API Contract, FastAPI Backend, Interactive Web UI & Docker Packaging  
> - **Bara Semangat R.** (`5025241144`) — Project Controller, Validator & Refiner: Cross-Layer Quality Control, Evaluation Execution, Report, Presentation & Repository Documentation

---

## 1. Introduction to the Case Study / Domain

### 1.1 Problem, Domain, and Background
Undergraduate students in the **Bachelor of Informatics Program (ITS Kurikulum 2023)** must navigate an eight-semester curriculum spanning core (*wajib*) and elective (*pilihan*) courses governed by strict multi-semester prerequisite chains, odd/even (*Ganjil/Genap*) term offering parity, per-semester credit (SKS) caps (`20–24 SKS`), and administrative milestone gates (such as `min_semester >= 4` for *Kerja Praktik* and `min_credits >= 120` for *Proposal Tugas Akhir*).

In practice, academic planning breaks down in three recurring ways:
1. **Hidden Prerequisite Chains:** Curriculum handbooks list immediate prerequisites as flat tables. Students rarely see the full multi-hop dependency chain required to unlock a Semester 6–7 elective (e.g., `EF234102 Sistem Digital -> EF234203 Organisasi Komputer -> EF234202 Sistem Operasi -> EF234303 Jaringan Komputer -> EF234502 Keamanan Informasi`).
2. **No Explicit Career–Curriculum Mapping:** Job postings specify concrete skills while curriculum handbooks list course titles. Without an explicit link between course learning outcomes (RPS) and occupational skill taxonomies, students choose electives by word of mouth rather than verifiable skill gaps.
3. **Late Failure Surprises:** Failing a single high-centrality bottleneck course (such as *Aljabar Linier* or *Jaringan Komputer*) can cascade across dozens of downstream courses (e.g., failing `EF234303` blocks 11 courses) and push graduation past Semester 8, yet students typically discover the conflict only when semester registration (FRS) rejects them.

### 1.2 Why a Knowledge-Based Approach Is Suitable
Academic study planning is fundamentally a **symbolic, rule-governed, constraint-satisfaction, and explanation-critical domain** rather than a purely statistical prediction problem:
- **Hard Constraint Soundness:** A purely statistical recommender or Large Language Model (LLM) can hallucinate prerequisites, violate *Ganjil/Genap* term parity, or exceed SKS credit caps. Symbolic reasoning (Prolog FOL + SymPy CNF + Z3 SMT) mathematically guarantees **zero constraint violations** (`0` invalid schedules) and produces **unsatisfiable cores** (*unsat cores*) explaining *why* a schedule cannot fit within 8 semesters.
- **Explainability & Provenance Metadata:** Academic advisors and students need to inspect *why* a course is recommended. The system returns graph paths and source labels for recommendations. However, the current CSVs do not preserve a citation for every course–skill or skill–profession mapping; some displayed source labels are generated defaults, not independently verified row-level citations (see Section 2.1).
- **Counterfactual (*What-If*) Reasoning:** Transitive closure over prerequisite graphs (`PREREQUISITE_OF*1..`) and re-solving under simulated failures enables exact causal delay analysis without requiring historical failure training datasets.

### 1.3 Objectives and Scope
- **Objectives:**
  1. **Model (RQ1):** Represent Informatics courses, prerequisites, skills, topics, and professions as a formal OWL 2 ontology + Neo4j Knowledge Graph validated with SPARQL (`0` cycles, `0` schema violations).
  2. **Plan & Personalize (RQ2):** Derive a personalized, prerequisite-valid, term-valid, SKS-valid semester-by-semester study plan from a student's structured transcript and target profession (or interest topic).
  3. **Explain & Simulate (RQ3):** Provide explicit graph-path explanations with provenance metadata for every recommendation and interactive *what-if* failure/skip delay simulation.
- **Scope:**
  - **In Scope:** ITS Informatics undergraduate curriculum (Semesters 1–8); **8 ESCO target professions** (**Data Scientist**, **Cybersecurity Analyst**, **Web Developer**, **AI & Computer Vision Engineer**, **Network & Distributed Systems Engineer**, **Mobile Application Developer**, **IT Governance & Systems Auditor**, **Simulation & Modeling Engineer**) plus optional **Hybrid 70/30 Secondary Track** & **Multi-Track Pivot Detection**; 2 exploration modes (Career-Targeted Planning & Interest-Topic Exploration); dual grade semantics (`>= C` unlocks prerequisites; `>= B` grants skill mastery; `C–BC` flagged as optional reviewable *weak skills*; `IN_PROGRESS` currently enrolled courses; `D/E` triggers retakes & downstream blocking); rich real-world academic variables enforced in Z3 (`current_semester`, target graduation `max_semester`, per-semester `semester_sks_caps`, **unavailable course offerings per semester**, **IPS credit-cap penalty** in What-If, **final-year co-requisite waiver** with advisor approval warning, `min_total_sks` / `min_elective_sks` graduation quotas, `workload_strategy` (`finish_fast` / `balanced` / `light_final_year`), `pinned` / `excluded` personal elective preferences, `internship_semester` 9-SKS cap preset, and `max_heavy_courses_per_sem` burnout limit); live full-stack web demo & automated evaluation.
  - **Out of Scope:** Direct institutional SIAKAD integration or persistent storage of real student PII; free-text CV/PDF OCR parsing; salary forecasting; hourly room timetable scheduling; cross-program MBKM courses (stretch goal).

---

## 2. Dataset / Knowledge Sources

### 2.1 Knowledge Acquisition Sources
The knowledge base is assembled using the sources below. The repository documents source categories, but does not currently preserve row-level evidence for every relationship:

| Source | Extracted Knowledge | Target Entities / Relations |
| :--- | :--- | :--- |
| **ITS Kurikulum 2023** | Course codes, titles, credits (SKS), default semesters, `core`/`elective` types, prerequisite pairs, administrative gates (`min_semester`, `min_credits`) | `:Course`, `:PREREQUISITE_OF`, `:COVERS` |
| **ESCO v1.2.1 (European Commission Taxonomy)** | Official skill UUID URIs (`http://data.europa.eu/esco/skill/...`), `pref_label`, `alt_labels`, occupational codes for the 8 professions, and `essential`/`optional` mappings | `:Skill`, `:Profession`, `:REQUIRED_FOR` |
| **Course Syllabi (RPS / Learning Outcomes)** | Course-to-skill mappings used by the project | `:TEACHES_SKILL` |
| **Synthetic Job Postings (10 for each of 3 professions; 30 total)** | Synthetic skill-demand mentions for Data Scientist, Cybersecurity Analyst, and Web Developer (`is_actual=false`) | `:JobPosting`, `:REQUIRES_SKILL`, `:FOR_PROFESSION`, `job_freq_count` |
| **Fictional Test Personas (`students.csv`, `transcripts.csv`)** | Anonymized test transcripts (**Rani**, **Budi**, **Sari**) plus 5 hand-labelled gold transcripts (`evaluation/gold_transcripts.json`) | Ephemeral `:PASSED` / `:FAILED` facts |

**Provenance limitation:** `v2/import/teaches_skill.csv` stores only `course_code,skill_id`; it has no `level`, `source`, or `advisor_reviewed` columns. The catalog loader currently supplies `practised`, a generated RPS label, and `advisor_reviewed=true` when those values are absent. The canonical CSV therefore does not distinguish introduced/practised/mastered mappings; these defaults are not evidence that each RPS was checked or approved by an advisor. Likewise, `required_for.csv` stores skill, profession, importance, and weight, but not a row-level citation. Job-demand observations come from explicitly synthetic postings and cover only three of the eight professions; weights for the other five are not supported by these postings. Therefore graph-path output and E4 measure structural metadata completeness, not independent source verification or expert approval.

### 2.2 Repository Dataset Versions (`import/` vs. `v2/import/`)
`v2/` is the latest corrected and validated knowledge base and is the default local and Docker runtime dataset. The repository retains root `import/` as a legacy compatibility snapshot. The backend (`CatalogRepository`) loads its source dynamically via `DATA_DIR`; set `DATA_DIR` to the root `import/` directory only when intentionally testing the legacy dataset.

| Metric | Legacy Baseline (`import/`) | Latest Validated Dataset (`v2/import/`) |
| :--- | :---: | :---: |
| **Courses (`:Course`)** | 109 (`49 Core`, `60 Elective`, incl. `min_semester` & `min_credits`) | 109 (`49 Core`, `60 Elective`, incl. `min_semester` & `min_credits`) |
| **Prerequisite Edges (`:PREREQUISITE_OF`)** | 49 (48 Peta Studi Bara tree edges + `EF234702 -> EF234801`, DAG, `0` cycles) | 49 (48 Peta Studi Bara tree edges + `EF234702 -> EF234801`, DAG, `0` cycles) |
| **Skills (`:Skill`)** | 38 ESCO v1.2.1 UUID skills (`SK01–SK38`) w/ `pref_label` & `alt_labels` | 38 official ESCO v1.2.1 UUID skills w/ `pref_label` & `alt_labels` |
| **Topics (`:Topic`)** | 9 penjurusan topics (`NETICS`, `NCC`, `AP`, `IIM`, `SE`, `ICV`, `AMC`, `GIGA`, `GENERAL`) | 9 penjurusan topics (`NETICS`, `NCC`, `AP`, `IIM`, `SE`, `ICV`, `AMC`, `GIGA`, `GENERAL`) |
| **Professions (`:Profession`)** | 8 legacy rows (`PROF_DS`, `PROF_CS`, `PROF_WD`, `PROF_AI`, `PROF_NC`, `PROF_ME`, `PROF_IT`, `PROF_SM`) | 8 canonical v2 rows (same 8 professions) |
| **Skill–Profession Edges (`:REQUIRED_FOR`)** | 78 legacy rows | 78 canonical v2 rows |
| **Course–Skill Edges (`:TEACHES_SKILL`)** | 121 (100% of 109 courses teach `>= 1` skill) | 121 (100% of 109 courses teach `>= 1` skill) |
| **Course–Topic Edges (`:COVERS`)** | 109 (exactly 1 topic per course) | 109 (exactly 1 topic per course) |
| **Job Postings (`:JobPosting`)** | — | 30 job postings (`180 :REQUIRES_SKILL` + `30 :FOR_PROFESSION`) |
| **OWL 2 Ontology & SPARQL Checks** | — | `v2/ontology/study_path.owl` (1,680 RDF triples, 164 named individuals, **7/7 SPARQL checks = 0 violations**) |

### 2.3 Representative Data Samples
- **`v2/import/courses.csv`:** `EF234406,Pembelajaran Mesin,3,4,core,0,0` | `EF234518,Penambangan Data,3,5,elective,0,0`
- **`v2/import/prerequisites.csv`:** `EF234104,EF234301,D,AND,Sistem Basis Data -> Pemrograman Web` | `ER234301,ER234402,D,AND,Perancangan Perangkat Lunak -> Konstruksi Perangkat Lunak`
- **`v2/import/teaches_skill.csv`:** `EF234406,SK06` | `EF234518,SK08`
- **`v2/import/required_for.csv`:** `SK06,PROF_DS,essential,1.0` | `SK08,PROF_DS,essential,0.95`
- **`v2/import/courses.csv` (admin gates):** `EF234603,Kerja Praktik,4,6,core,4,0` | `EF234702,Proposal Tugas Akhir,2,7,core,0,120`

---

## 3. Method

### 3.1 Knowledge Representations Selected & Rationale
Each KBE technique in the hybrid architecture has a single, non-overlapping responsibility:

| KR Technique | Artifact(s) | Exact Responsibility & Rationale |
| :--- | :--- | :--- |
| **OWL 2 Ontology (Protégé)** | `v2/ontology/study_path.owl`, `study_path.ttl` | Formal TBox schema (`Course`, disjoint `CoreCourse`/`Elective`, `Skill`, `Topic`, `Profession`), `owl:TransitiveProperty` on `prerequisiteOf` & `subTopicOf`, `owl:inverseOf`, domain/range axioms, and ABox individuals (1,680 triples, 164 named individuals). |
| **SPARQL Validation Gate** | `v2/sparql/consistency_checks.rq`, `run_sparql_checks.py` | Pre-export automated consistency verification (`CHECK_A`–`CHECK_G`): labels, domain/range conformance, disjointness, unique course subtype, ESCO URI completeness, DAG acyclicity, and non-empty skill/topic links (`0` violations). |
| **Knowledge Graph (Neo4j + Cypher + GDS)** | `v2/cypher/01_schema_and_import.cypher`, `v2/cypher/02_core_queries_and_validation.cypher`, `backend/app/reasoning/neo4j_client.py` | Optional live property-graph analytics when Neo4j is enabled and seeded: prerequisite closure (`Q1`), earliest semester (`Q2`), provenance paths (`Q4`), bottleneck/failure analysis (`Q5`), and topic traversal (`Q6`). The backend otherwise uses its in-memory DAG fallback for graph analytics. |
| **Propositional Logic (SymPy CNF)** | `backend/app/reasoning/prereq_cnf.py` | Normalizes compound boolean prerequisite expressions (e.g., `EF234101 & (EF234202 | EF234203)`) into canonical Conjunctive Normal Form (CNF) clauses via `sympy.logic.boolalg.to_cnf` shared identically by Prolog and Z3. |
| **First-Order Logic (SWI-Prolog)** | `backend/app/reasoning/rules.pl`, `prolog_engine.py` | Deductive student inference rules (`has_skill/3`, `weak_skill/6`, `eligible/3` over CNF clauses, `gap/4`, `recommend/6`, `blocked/3`) enforcing dual grade semantics (`pass_threshold >= C`, `skill_threshold >= B`). |
| **Constraint Solving (Z3 MaxSMT + Unsat Core)** | `backend/app/reasoning/planner_z3.py`, `planner_greedy.py` | Pseudo-Boolean (`PbLe`/`PbEq`/`PbGe`) + WMaxSAT (`add_soft`) semester packer enforcing CNF prerequisites, odd/even term parity, SKS caps, earliest semester, and `min_credits` gates; extracts genuine minimal `unsat_core()` via `assert_and_track` on UNSAT; automatic greedy topological fallback on `5000ms` timeout. |

### 3.2 Reasoning & Knowledge Processing Pipeline

```mermaid
flowchart LR
    IN["Student Input<br/>(Transcript, SKS Caps, Target)"] --> PROLOG["FOL rules<br/>SWI-Prolog or Python fallback"]
    KB["OWL + SPARQL Gate<br/>v2/import/*.csv -> Neo4j when enabled"] --> GDS["Neo4j Cypher & GDS<br/>Q1-Q6, when enabled"]
    KB --> CNF["SymPy CNF Parser<br/>Boolean prereqs -> CNF clauses"]
    CNF --> PROLOG
    CNF --> Z3["Z3 MaxSMT Packer<br/>PB SKS caps + CNF prereqs<br/>+ Ganjil/Genap + Unsat Core"]
    GDS --> Z3
    PROLOG --> Z3
    Z3 -->|"Timeout / Cut"| FB["Greedy Topological Fallback"]
    Z3 --> OUT["Explained Study Plan<br/>Sem 1-8 (+Extended), Graph Paths,<br/>Readiness & What-If Diff"]
    FB --> OUT
```

### 3.3 Skill Weighting, Elective Utility & Z3 Formulation
- **Combined Skill Weight:**
  $$\text{combined\_weight}(K, J) = 0.6 \times W_{\text{esco}}(K, J) + 0.4 \times \left(\frac{\text{job\_freq\_count}(K, J)}{10}\right)$$
  where $W_{\text{esco}} = 1.0$ (`essential`) or $0.5$ (`optional`).
- **Elective Utility:**
  $$\text{utility}(C, J, S) = \sum_{K \in \text{gap}(S, J) \cap \text{teaches}(C)} \left(\text{combined\_weight}(K, J) \times L(C, K)\right)$$
  with teaching level $L \in \{1.0\text{ (mastered)}, 0.75\text{ (practised)}, 0.5\text{ (introduced)}\}$ plus a $0.25\times$ specialization tie-breaker for career electives reinforcing already-mastered required skills.
- **Z3 3-Phase Packing Strategy (`planner_z3.py`):**
  1. **Phase 1 (SAT Feasibility):** Encodes boolean assignment variables $x_{c,t}$ (course $c$ in valid semester $t$ pruned by `earliest_semester`, `min_semester`, and *Ganjil/Genap* parity), CNF prerequisite implications $x_{c,t} \Rightarrow \bigvee_{p \in \text{clause}, s < t} x_{p,s}$, cumulative credit gates (`PbGe`), and per-semester SKS caps (`PbLe`). The report does not claim a fixed per-phase latency: the exposed `solve_time_ms` measures the full reasoning-engine request, and the recorded case studies took about `3.19s` and `18.22s`.
  2. **Phase 2 (Minimum-Horizon Push/Pop):** Incrementally tightens the graduation horizon $S^*$ using Z3 `push()`/`pop()` to guarantee the earliest possible graduation semester.
  3. **Phase 3 (WMaxSAT Placement Polish):** Uses `z3.Optimize()` soft clauses (`add_soft`) to prioritize retakes and high-centrality bottlenecks in earlier semesters.
  4. **Unsat Core Diagnostics:** When Phase 1 proves `UNSAT` within `max_semester`, a tracked `z3.Solver()` with `assert_and_track` extracts the genuine minimal `unsat_core()` (`cap_sem_*`, `term_*`, `prereq_*`, `req_core_*`, `req_retake_*`), maps IDs to human-readable remediation buttons, and computes an extended-horizon Z3 preview.

---

## 4. Implementation

### 4.1 System Architecture & Technology Stack
- **Backend (`backend/`):** Python 3.12 in Docker, **FastAPI**, Pydantic v2 (`app/models/schemas.py`), `ReasoningProvider` protocol (`app/providers/base.py`), `HybridReasoningEngine` (`app/reasoning/engine.py`), Neo4j driver (optional live graph analytics), SymPy (`>=1.13,<2.0`), Z3 (`>=4.13,<5.0` per `backend/requirements.txt`), and SWI-Prolog (bundled in `backend/Dockerfile`, with a Python fallback when unavailable).
- **Frontend (`frontend/`):** **React 18 + Vite + TypeScript + Tailwind CSS + React Flow (`@xyflow/react`)**, structured as a desktop sidebar workspace (`256px` sidebar + fluid `1440px` canvas) using IBM Plex Sans & IBM Plex Mono typography:
  1. **Transcript & Goal Builder (`TranscriptForm.tsx`):** Sample presets (`Rani`, `Budi`, `Sari`), searchable semester-grouped course ledger with dual-grade pills, Target Profession vs. Interest Topic selector, religion selector (MK Agama, default Agama Islam), per-semester SKS caps, and collapsible Academic Policy controls.
  2. **Study Plan Board (`SemesterBoard.tsx`):** Unified 4-column summary strip (`Readiness / Holds`, `Skill gaps / Missing`, `Blocked downstream`, `Graduation horizon`), compact expandable Z3 `Unsat core` bar with 1-click remediation, reviewable `C–BC` skills strip, and ruled semester timeline columns (`Explain | Fail | Skip`).
  3. **Explanation Drawer (`ExplanationDrawer.tsx`):** Interactive React Flow blueprint subgraph (`Prereq -> Course -> Skill -> Profession`) with clickable edge provenance citations + **Reasoning trace** tab showing live Prolog derivations, SymPy CNF clauses, Cypher queries, and solver runtime.
  4. **Career Readiness Comparison (`ReadinessCompare.tsx`):** Side-by-side cards for all 8 professions + collapsible 28-pair pairwise elective differentiation matrix (E2).
  5. **What-If Simulator (`WhatIfSimulator.tsx`):** Fail/Skip cascade simulator showing graduation delay, blocked causal chains, Before vs. After schedule diff, and Revised semester timeline toggle.
  6. **Topic Explorer (`TopicExplorer.tsx`):** Semantic topic hierarchy browser (`IS_A` / `PART_OF`) with skill mastery status and prerequisite depth.
- **Deployment (`docker-compose.yml`):** One-command multi-container stack bundling `neo4j:5.25` (with GDS plugin), `backend` (with native `swi-prolog-nox`, `sympy`, `z3-solver`), and `frontend` (Nginx SPA + `/api` reverse proxy). The compose stack mounts the canonical v2 data and Cypher directories into Neo4j; the backend's Neo4j integration remains disabled by default until the graph is seeded and `NEO4J_ENABLED=true` is configured.

### 4.2 Concrete Input → Processing → Output Examples (Live Engine)
All examples below were generated by executing `evaluation/generate_case_studies.py` against the `HybridReasoningEngine` (`REASONING_MODE=live`; full log in [`evaluation/reports/case_study_evidence.md`](../evaluation/reports/case_study_evidence.md)). The recorded run used the Python FOL and in-memory graph fallbacks, not native SWI-Prolog or live Neo4j/GDS. Its `solve_time_ms` is end-to-end engine time.

#### Example A — Rani (Sem 3 · Data Scientist · Failed `EF234103 Aljabar Linier`)
- **Input:** `current_semester = 3`, target = `PROF_DS (Data Scientist)`, `default_max_sks = 24`, transcript of 10 courses — passed 9 courses (`EF234101 Dasar Pemrograman A`, `SM234101 Kalkulus 1 AB`, `SM234201 Kalkulus 2 B`, `EF234201 Struktur Data A`, `EF234104 Sistem Basis Data A`, `EF234305 Matematika Diskrit AB`, `EF234402 Probabilitas dan Statistik A`, `EF234404 Manajemen Basis Data AB`, `EK234201 Konsep Kecerdasan Artifisial B`), **failed `EF234103 Aljabar Linier (E)`**.
- **Processing (`3186.26 ms`):**
  - *Prolog `has_skill` (Holds):* Python (computer programming), Statistics, Algebra, Algorithms, Sql.
  - *Prolog `gap` (Missing):* Machine learning, Data mining, Deep learning, Analyse big data, Natural language processing, Cloud technologies, Computer vision.
  - *Prolog `blocked` (Downstream of `EF234103`):* `EF234204 Komputasi Numerik`.
  - *Sample SymPy CNF clauses:* `CNF(EF234202): EF234102 ; CNF(EF234203): EF234102 ; CNF(EF234204): EF234103 ; CNF(EF234301): EF234104`.
  - *Z3 Genuine `unsat_core()` within Sem 8:* `prereq_EF234202_0`, `prereq_EF234303_0`, `prereq_EF234502_0`, `req_core_EF234502`, `term_EF234303`, `term_EF234502` — mathematically proving that the unpassed odd/even prerequisite chain `Sistem Digital -> Sistem Operasi -> Jaringan Komputer -> Keamanan Informasi` cannot fit inside Sem 8.
- **Output:** Extended schedule `Sem 4–10` (`11/24`, `21/24`, `14/24`, `24/24`, `20/24`, `17/24`, `10/24` SKS), status `extended`, readiness `45.7% -> 64.4%`. Because the default religion is Agama Islam, only `UG234901 Agama Islam` is scheduled among the six mutually-exclusive MK Agama (in **Sem 6**). `EF234103 Aljabar Linier` is retaken in **Sem 5 (Ganjil)** strictly before `EF234204 Komputasi Numerik` in **Sem 8 (Genap)**; `EF234702 Proposal Tugas Akhir` (Sem 9) strictly precedes `EF234801 Tugas Akhir` (Sem 10); `EF234406 Pembelajaran Mesin` is scheduled in **Sem 4 (Genap)** and `EF234518 Penambangan Data` in **Sem 5 (Ganjil)** as a recommended elective (utility `0.71`, teaches Data mining with direct ESCO & Indonesian job-posting provenance). The explanation for `EF234406` states: *"Compulsory core course scheduled in Semester 4; also builds Machine learning required for Data Scientist."*

#### Example B — Dual-Grade Boundary (`C`/`BC` Weak Skills vs. `>= B` Mastery)
- **Input:** `current_semester = 2`, `EF234101 (C)`, `EF234201 (BC)`, `EF234103 (B)`; policy `pass_threshold = C`, `skill_threshold = B`.
- **Processing & Output:** `Algebra` is inferred as **mastered** (`>= B`), while `Python (computer programming) (C)` and `Algorithms (BC)` are flagged as **reviewable weak skills** (`weak_skill`). Neither `EF234101` nor `EF234201` is forced into retake (`in schedule = False`), and downstream courses `EF234302 Pemrograman Berorientasi Objek` and `EK234201 Konsep Kecerdasan Artifisial` (both scheduled in **Semester 3**) are cleanly unlocked.

#### Example C — What-If Failure Simulation (Budi · Cybersecurity Analyst · Simulated Fail `EF234303`)
- **Input:** Budi (Sem 4, `PROF_CS`), passed `EF234101 Dasar Pemrograman`, `EF234203 Organisasi Komputer`, `EF234102 Sistem Digital`, `EF234201 Struktur Data`, `EF234202 Sistem Operasi`, `EF234303 Jaringan Komputer`; toggling `EF234303 Jaringan Komputer` to `fail`.
- **Processing (`18220.29 ms`) & Output:** Identifies **8 blocked downstream courses** (`EF234401`, `EF234502`, `EF234506`, `EF234507`, `EF234604`, `EF234606`, `EF234625`, `EF234705`) with causal chains such as `EF234303 -> EF234401` (*Pemrograman Jaringan*, depth 1) `-> EF234705` (*Forensik Digital*, depth 2), `EF234303 -> EF234502` (*Keamanan Informasi*, depth 1), `EF234303 -> EF234506` (*Teknologi Antar Jaringan*, depth 1), and re-solves the schedule (`Baseline Sem 12 -> Revised Sem 12`, `+0` semesters, delaying `EF234502`, `EF234104`, `EF234302`, `EF234404`, `EF234501`, `EF234504`, and moving `UG234914` earlier). Both baseline and revised plans continue to schedule only the selected `UG234901 Agama Islam`.

---

## 5. Evaluation

### 5.1 Test Case Design & Domain Coverage
The evaluation suite (`evaluation/`) maps one quantitative or empirical measure to each research question:
- **5 Gold Transcripts (`evaluation/gold_transcripts.json`):** Span diverse academic standings — Sem 3 DS student with failed Linear Algebra (`GOLD_01`), Sem 4 Cybersecurity foundation (`GOLD_02`), Sem 4 Web Dev foundation (`GOLD_03`), Sem 3 dual-grade `C/BC` vs `B` vs `D` boundary (`GOLD_04`), and Sem 5 advanced multi-domain student (`GOLD_05`).
- **30 What-If Scenarios (`5 transcripts × 3 professions × 2 fail/skip events`):** Stress-test prerequisite DAG ordering, odd/even term parity, SKS caps, retake prioritization, and extended-horizon overflow under realistic disruptions.
- **16 Automated Pytest Unit & Integration Tests (`backend/tests/test_api.py`, `test_reasoning.py`):** Verify all 7 REST endpoints, SymPy compound CNF laws & injection safety, Prolog FOL dual-grade rules, graph analytics and Q1 closure through the Neo4j client (in-memory fallback in the default test configuration), Z3 `unsat_core()` extraction, Greedy fallback, mutual exclusivity of the six MK Agama (only the selected religion is scheduled, what-if preserves selection), and full compatibility with the enriched **`v2/import/`** (109 courses, 38 ESCO UUID skills, 30 job postings, `min_semester=4`, `min_credits=120`).

### 5.2 Summary of Evaluation Results

| Measure | RQ | Protocol & Evidence Artifact | Result / evidence freshness | Pass Target | Status |
| :--- | :---: | :--- | :--- | :--- | :---: |
| **OWL/SPARQL Consistency** | RQ1 | 7 SPARQL checks on `v2/ontology/study_path.owl` (`v2/validation/sparql_consistency_report.md`) | **7/7 checks, `0` violations** (1,680 triples, 164 named individuals, `0` cycles) | `0` violations | **PASS** |
| **E1 — Plan Validity** | RQ2 | 30 plans (`evaluation/verify_validity.py`) | **Saved prior run: `30 / 30` valid, `0` violations; not rerun in the v2 refresh** | `0` violations | **PASS — prior run** |
| **E2 — Profession Differentiation** | RQ2 | Pairwise elective symmetric diff on Sem 3–4 transcripts (`evaluation/verify_differentiation.py`) | **Rerun on canonical v2: 28 profession pairs per transcript (8 professions); minimum diff = `7` courses** | `>= 3` courses | **PASS — v2 rerun** |
| **E3 — Skill Inference Accuracy** | RQ1 | 5 hand-labelled gold transcripts (`evaluation/evaluate_inference.py`) | **Saved prior run: Micro & Macro P = `1.0000`, R = `1.0000`, F1 = `1.0000` (5/5 weak-skill exact match); not rerun in the v2 refresh** | `>= 0.85` | **PASS — prior run** |
| **E4 — Structural Provenance Metadata Completeness** | RQ3 | 90 recommended elective placements across 15 plans (`evaluation/verify_provenance.py`) | **Rerun on canonical v2: `90 / 90` (`100.0%`) with non-empty paths and source labels; does not validate the underlying citations or expert approval** | `100%` metadata complete | **PASS — structural check** |
| **E4 — Advisor Path Review** | RQ3 | Domain expert review of 20 paths (`evaluation/advisor_path_rubric.md`) | Instrument and 20 sampled paths prepared; human execution pending | `>= 80%` valid | **Pending Human Review** |
| **E5 — Student Usefulness** | RQ3 | 5–10 volunteer students, 1–5 Likert, zero PII (`evaluation/student_survey_form.md`) | Ephemeral session protocol and 6-item survey prepared; human execution pending | Median `>= 4.0` | **Pending Human Study** |
| **Automated Test Suite** | All | `pytest` (`test_api.py` + `test_reasoning.py`) | **`16 / 16` PASSED** in `141.33s` against canonical `v2/import/` on 2026-12-16 (incl. 109-course & MK Agama exclusivity tests); evidence: [`backend_test_execution.md`](../evaluation/reports/backend_test_execution.md) | 100% pass | **PASS** |

Full detailed tables are stored in [`evaluation/reports/evaluation_report.md`](../evaluation/reports/evaluation_report.md) and [`evaluation/reports/evaluation_results.json`](../evaluation/reports/evaluation_results.json).

### 5.3 Discussion, Limitations, and Possible Improvements
- **Strengths Demonstrated:**
  1. Switching from `MockReasoningProvider` to the live `HybridReasoningEngine` (SymPy + Prolog + Z3) required **zero frontend modifications**, confirming clean architectural separation.
  2. Z3's `unsat_core()` produced genuinely insightful academic explanations (pinpointing the exact `EF234102 -> EF234203 -> EF234202 -> EF234303` odd/even prerequisite chain that cannot fit within Semester 8 for Rani, forcing an extended schedule through Semester 11).
  3. All 8 professions achieve a minimum pairwise elective differentiation of `7` courses across 28 pairs per transcript (`>= 3` target), ensuring career plans are meaningfully distinct rather than repeating the default curriculum.
- **Honest Limitations:**
  1. **Evaluation Freshness and Human Validation:** E2, structural E4, SPARQL, and the backend test suite have current v2 evidence. E1 and E3 are retained prior-run results, not refreshed v2 results. The planned **E4 Advisor Path Review** and **E5 Student Usefulness** sessions remain pending.
  2. **Provenance Evidence Scope:** Structural provenance checks confirm that expected paths and source labels are returned. The current CSV mappings do not preserve per-edge citations, and some labels/statuses are runtime defaults; this check is not independent source verification or advisor approval.
  3. **Synthetic Job Postings in `v2/`:** The 30 job postings in `v2/import/job_postings.csv` are explicitly marked `(NOT ACTUAL)` and cover only three professions; integrating employer-verified Indonesian postings could improve market-demand evidence.
  4. **Local SWI-Prolog Fallback on Windows:** Native `swipl` executes automatically inside Docker (`backend/Dockerfile` installs `swi-prolog-nox`), whereas developer workstations without `swipl` installed rely on the Python fallback in `prolog_engine.py`.
  5. **Single-Program Scope & No Room Timetabling:** Current data models ITS Informatics (`EF234xxx`) without class-hour conflict resolution or cross-department MBKM electives.
- **Future Improvements:**
  1. Support multi-program / MBKM catalogs via a `program_id` namespace and admin CSV upload UI.
  2. Add GPA/IPK trajectory forecasting alongside credit-cap rules (since ITS SKS limits dynamically depend on prior semester IPS).
  3. Integrate live SIAKAD transcript export import (client-side JSON/CSV parse only, preserving zero-PII ephemeral privacy).

# Study Path Planner — Knowledge-Based Academic Planning System

> **Course:** Rekayasa Sistem Berbasis Pengetahuan (RSBP / Knowledge-Based Engineering) — Class D, Informatics ITS
> **Repository:** [`azaregon/FP-RSBP`](https://github.com/azaregon/FP-RSBP)

**Study Path Planner** derives prerequisite-valid, term-valid (*Ganjil*/*Genap*), semester-by-semester study plans (Semesters 1–8) for ITS Informatics undergraduates across **8 ESCO target professions** (**Data Scientist**, **Cybersecurity Analyst**, **Web Developer**, **AI & Computer Vision Engineer**, **Network & Distributed Systems Engineer**, **Mobile Application Developer**, **IT Governance & Systems Auditor**, and **Simulation & Modeling Engineer**) or areas of interest, complete with **graph-based provenance explanations** and **interactive what-if failure simulation**.

---

## Team Ownership

| Member | NRP | Layer | Responsibilities |
| :--- | :--- | :--- | :--- |
| **Ananda Aryasatya Z.A.** | `5025241142` | **Layer 1 Lead Builder & Knowledge Source Owner** | Develops the knowledge base and ontology, including curriculum/ESCO/RPS data acquisition and cleaning, CSV sources, Protégé `.owl` artifacts, SPARQL validation, and Neo4j import seeds. Collaborates with Adrian on reasoning integration with the knowledge graph. |
| **Adrian Afzal Zaidana** | `5025241151` | **Layer 2–3 Lead Builder** | Collaborates with Ananda on the Cypher/GDS, SWI-Prolog, SymPy CNF, Z3, and greedy reasoning components. Develops the FastAPI backend, shared JSON contract, web interface, Docker configuration, and evaluation tooling. |
| **Bara Semangat R.** | `5025241144` | **Project Controller, Validator & Refiner** | Controls scope and cross-layer consistency, validates the reasoning system and results, refines the methodology and implementation, executes the full evaluation suite, and produces the final report, presentation materials, and repository guidance. |

---

## Architecture & Repository Layout

**Dataset versioning:** `v2/` is the latest corrected and validated knowledge base and the default local/Docker runtime dataset. `import/` is retained as a legacy compatibility snapshot. The canonical `v2/import/` dataset contains eight professions; synthetic job-posting evidence covers Data Scientist, Cybersecurity Analyst, and Web Developer.

```text
FP-RSBP/
├── import/                           # Legacy compatibility baseline (109 courses, 38 skills, 8 professions, 9 topics)
├── cypher/                           # Neo4j schema, import, and core validation Cypher scripts
├── backend/                          # FastAPI orchestrator & shared ReasoningProvider contract
│   ├── app/
│   │   ├── main.py                   # FastAPI entrypoint
│   │   ├── config.py                 # Environment settings (REASONING_MODE=mock|live)
│   │   ├── models/schemas.py         # Locked Pydantic v2 JSON API contract (Ananda <-> Adrian)
│   │   ├── repositories/catalog.py   # Live CSV graph loader with backward-compatible safe defaults
│   │   ├── providers/
│   │   │   ├── base.py               # ReasoningProvider Protocol
│   │   │   ├── mock_provider.py      # Deterministic mock provider (REASONING_MODE=mock)
│   │   │   └── live_provider.py      # Live adapter delegating to Layer 2 HybridReasoningEngine
│   │   ├── reasoning/                # Layer 2 Hybrid Reasoning Engine (Ananda + Adrian)
│   │   │   ├── engine.py             # HybridReasoningEngine orchestrator
│   │   │   ├── neo4j_client.py       # Cypher Q1-Q6 & Neo4j GDS client (with DAG fallback)
│   │   │   ├── prereq_cnf.py         # SymPy boolean prerequisite CNF normalizer
│   │   │   ├── prolog_engine.py      # SWI-Prolog subprocess JSON bridge (+ FOL fallback)
│   │   │   ├── rules.pl              # SWI-Prolog FOL rules (has_skill, weak_skill, eligible, gap, recommend, blocked)
│   │   │   ├── planner_z3.py         # Z3 MaxSMT semester packer + genuine unsat_core() extractor
│   │   │   └── planner_greedy.py     # Deterministic topological greedy fallback scheduler
│   │   └── api/v1/routes.py          # 7 REST endpoints
│   └── tests/                        # Pytest suites (test_api.py & test_reasoning.py)
├── frontend/                         # React 18 + Vite + TypeScript + Tailwind + React Flow SPA
│   └── src/components/
│       ├── TranscriptForm.tsx        # Screen 1: Presets, transcript checklist, goals, SKS caps, policy
│       ├── SemesterBoard.tsx         # Screen 2: Sem 1–8 timeline, unsat diagnostics, weak skills
│       ├── ExplanationDrawer.tsx     # Screen 3: Interactive React Flow graph + KBE Reasoning Trace
│       ├── ReadinessCompare.tsx      # Screen 4: 8-profession readiness + 28-pair E2 diff matrix
│       ├── WhatIfSimulator.tsx       # Screen 5: Fail/Skip cascade simulator + Before/After diff
│       └── TopicExplorer.tsx         # Semantic Topic hierarchy explorer (IS_A / PART_OF)
├── evaluation/                       # Full E1–E5 evaluation assets & automated runner
│   ├── gold_transcripts.json         # 5 hand-labelled gold transcripts (fictional, zero PII)
│   ├── verify_validity.py            # E1: 30 plans validity checker (0 violations)
│   ├── verify_differentiation.py     # E2: Pairwise elective differentiation (>= 3 courses)
│   ├── evaluate_inference.py         # E3: Skill inference Precision / Recall / F1
│   ├── verify_provenance.py          # E4: Automated 100% structural provenance check
│   ├── generate_case_studies.py      # Reproducible live Input -> Processing -> Output evidence
│   ├── run_all.py                    # Runs E1–E4 and writes evaluation/reports/evaluation_report.md
│   ├── advisor_path_rubric.md        # E4: 20-path advisor evaluation template
│   └── student_survey_form.md        # E5: Zero-PII volunteer student Likert survey
├── docs/
│   ├── FINAL_PROJECT_GUIDELINES.md   # Final Project guidelines
│   └── FINAL_PROJECT_REPORT.md       # Complete 5-component Final Project Report
├── v2/                               # Canonical latest KB (109 courses, 8 professions, 30 synthetic jobs, OWL 2 + 7/7 SPARQL)
└── docker-compose.yml                # Neo4j (+ GDS), FastAPI backend, React Nginx frontend
```

---

## Quickstart

### Option A: One-Command Docker Compose

```bash
docker compose up --build
```

- **Web UI:** http://localhost:5173
- **FastAPI OpenAPI Docs:** http://localhost:8000/docs
- **Neo4j Browser:** http://localhost:7474 (`neo4j` / `studypath123`)

The Compose stack mounts `v2/import/` into Neo4j's import directory and `v2/cypher/` at `/cypher`; no CSV copy is needed. From the repository root, seed the graph with:

```powershell
docker compose exec neo4j cypher-shell -u neo4j -p studypath123 -f /cypher/01_schema_and_import.cypher
```

The backend uses its in-memory graph fallback by default; to use the seeded Neo4j graph, set `NEO4J_ENABLED=true` in `.env` and recreate the backend container after seeding.

### Option B: Local Development (Windows PowerShell / Linux / macOS)

#### 1. Backend (FastAPI)

```powershell
python -m venv backend\.venv
backend\.venv\Scripts\pip.exe install -r backend\requirements.txt
Push-Location backend
.\.venv\Scripts\uvicorn.exe app.main:app --reload --port 8000
```

#### 2. Frontend (React + Vite)

```powershell
Push-Location frontend
npm install
npm run dev
```

Open **http://localhost:5173** (Vite automatically proxies `/api/*` to `http://127.0.0.1:8000`). The backend defaults to `v2/import/`; set `DATA_DIR` to the root `import/` directory only when intentionally testing the legacy dataset.

---

## REST API Contract (`/api/v1`)

| Method & Path | Description |
| :--- | :--- |
| `GET /api/v1/health` | Reasoning mode (`mock`\|`live`), component readiness (`neo4j`, `gds`, `prolog`, `sympy`, `z3`), and graph stats |
| `GET /api/v1/catalog` | Full ITS Informatics catalog (`courses`, `skills`, `professions`, `topics`, fictional `presets`) |
| `POST /api/v1/plan/generate` | Generates a constraint-valid Sem 1-8 study plan + explanations, unsat diagnostics, extended plan, and KBE trace. Accepts `religion` (`islam` default, `kristen`, `katolik`, `hindu`, `buddha`, `khonghucu`) to schedule exactly one of the six MK Agama (`UG234901`-`UG234906`) |
| `POST /api/v1/plan/what-if` | Simulates failing/skipping courses -> blocked causal chains, graduation delay, and Before/After diff (inherits `religion`) |
| `POST /api/v1/readiness/compare` | Side-by-side readiness across Data Scientist, Cybersecurity Analyst, Web Developer + E2 diff matrix |
| `GET / POST /api/v1/topics/{topic_id}/explore` | Semantic `IS_A` / `PART_OF` topic exploration with optional transcript mastery status |
| `GET /api/v1/courses/{code}/graph` | Interactive justification subgraph (`PREREQUISITE_OF`, `TEACHES_SKILL`, `REQUIRED_FOR`) with provenance |

### Layer 2 Live Hybrid Reasoning Engine (`REASONING_MODE=live`)

By default, the backend runs in **`REASONING_MODE=live`** using `backend/app/reasoning/engine.py` (`HybridReasoningEngine`):
- **Cypher Q1–Q6 & GDS (`v2/cypher/02_core_queries_and_validation.cypher`, `neo4j_client.py`):** Runs against Neo4j Bolt when `NEO4J_ENABLED=true` and the graph is seeded, with automatic in-memory DAG fallback otherwise.
- **SymPy CNF (`prereq_cnf.py`):** Normalizes compound boolean prerequisite expressions (`A & (B | C)`) via `sympy.logic.boolalg.to_cnf`.
- **SWI-Prolog (`rules.pl`, `prolog_engine.py`):** Runs native `swipl` subprocess JSON inference when SWI-Prolog is installed (bundled automatically in `backend/Dockerfile`), with an exact Horn-clause fallback on hosts without `swipl`.
- **Z3 MaxSMT + Unsat Core (`planner_z3.py`):** Packs semesters under CNF prerequisites, Ganjil/Genap parity, and SKS caps, extracts genuine minimal `unsat_core()` diagnostics on UNSAT, and falls back to `planner_greedy.py` on timeout (`5000ms`) or when `planner_engine="greedy"`.
- **Mutually-Exclusive MK Agama:** All six religion courses remain in the 109-course catalog, but the planner schedules only the student's selected `religion` (default Agama Islam / `UG234901`). The other five are excluded, and if the transcript already passed/in-progress any religion course, no additional MK Agama is scheduled.
- Set `REASONING_MODE=mock` to switch back to `MockReasoningProvider` for debugging.

---

## Testing & Evaluation (E1–E5)

### Backend Tests
```powershell
Push-Location backend
.\.venv\Scripts\pytest.exe -v
```

### Automated Evaluation Suite (E1–E4)
```powershell
backend\.venv\Scripts\python.exe evaluation\run_all.py
```

Latest automated baseline results (saved to [`evaluation/reports/evaluation_report.md`](evaluation/reports/evaluation_report.md)):
- **E1 Plan Validity:** `30 / 30` valid plans, **`0` violations** (Pass)
- **E2 Profession Differentiation:** minimum pairwise symmetric diff = **`7` courses** (Target `>= 3`, Pass)
- **E3 Skill Inference Accuracy:** Micro **Precision = `1.0000`, Recall = `1.0000`, F1 = `1.0000`** across 5 gold transcripts (Target `>= 0.85`, Pass)
- **E4 Structural Provenance:** **`90 / 90` (`100.0%`)** recommended electives return complete graph paths & provenance sources (Pass)
- **E4 Advisor Path Review & E5 Student Usefulness:** Ready for live collection via [`evaluation/advisor_path_rubric.md`](evaluation/advisor_path_rubric.md) and [`evaluation/student_survey_form.md`](evaluation/student_survey_form.md).

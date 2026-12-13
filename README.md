# Study Path Planner — Knowledge-Based Academic Planning System

> **Course:** Rekayasa Sistem Berbasis Pengetahuan (RSBP / Knowledge-Based Engineering) — Class D, Informatics ITS
> **Repository:** [`azaregon/FP-RSBP`](https://github.com/azaregon/FP-RSBP)

**Study Path Planner** derives prerequisite-valid, term-valid (*Ganjil*/*Genap*), semester-by-semester study plans (Semesters 1–8) for ITS Informatics undergraduates toward a target career (**Data Scientist**, **Cybersecurity Analyst**, or **Web Developer**) or area of interest, complete with **graph-based provenance explanations** and **interactive what-if failure simulation**.

---

## Team Ownership

| Member | NRP | Layer | Responsibilities |
| :--- | :--- | :--- | :--- |
| **Ananda Aryasatya Z. A.** | `5025241142` | **Layer 1: Knowledge Base & Ontology** | Curriculum CSVs (`import/*.csv`), ESCO/RPS/Job provenance, Protégé `.owl`, SPARQL checks, `cypher/00–04` |
| **Bara Semangat R.** | `5025241144` | **Layer 2: Hybrid Reasoning Engine** | Cypher Q1–Q6 + Neo4j GDS, SWI-Prolog inference rules, SymPy CNF parser, Z3 MaxSMT semester packer + unsat core (`LiveReasoningProvider`) |
| **Adrian Afzal Zaidana** | `5025241151` | **Layer 3: API, Demo UI & Evaluation** | Shared JSON contract (`schemas.py`), FastAPI backend + `MockReasoningProvider`, 5-screen React + Vite Demo UI, Docker Compose, E1–E5 Evaluation Suite |

---

## Architecture & Repository Layout

```text
FP-RSBP/
├── import/                           # ITS Informatics curriculum CSVs (61 courses, 21 skills, 3 professions)
├── cypher/                           # Neo4j schema, import, and core validation Cypher scripts
├── backend/                          # FastAPI orchestrator & shared ReasoningProvider contract
│   ├── app/
│   │   ├── main.py                   # FastAPI entrypoint
│   │   ├── config.py                 # Environment settings (REASONING_MODE=mock|live)
│   │   ├── models/schemas.py         # Locked Pydantic v2 JSON API contract (Bara <-> Adrian)
│   │   ├── repositories/catalog.py   # Live CSV graph loader with backward-compatible safe defaults
│   │   ├── providers/
│   │   │   ├── base.py               # ReasoningProvider Protocol
│   │   │   ├── mock_provider.py      # Deterministic constraint-valid provider (Layer 3 parallel track)
│   │   │   └── live_provider.py      # Plug-in adapter for Bara's Layer 2 engine
│   │   └── api/v1/routes.py          # 7 REST endpoints
│   └── tests/test_api.py             # Pytest suite (8 end-to-end tests)
├── frontend/                         # React 18 + Vite + TypeScript + Tailwind + React Flow SPA
│   └── src/components/
│       ├── TranscriptForm.tsx        # Screen 1: Presets, transcript checklist, goals, SKS caps, policy
│       ├── SemesterBoard.tsx         # Screen 2: Sem 1–8 timeline, unsat diagnostics, weak skills
│       ├── ExplanationDrawer.tsx     # Screen 3: Interactive React Flow graph + KBE Reasoning Trace
│       ├── ReadinessCompare.tsx      # Screen 4: 3-profession readiness + E2 diff matrix
│       ├── WhatIfSimulator.tsx       # Screen 5: Fail/Skip cascade simulator + Before/After diff
│       └── TopicExplorer.tsx         # Semantic Topic hierarchy explorer (IS_A / PART_OF)
├── evaluation/                       # Full E1–E5 evaluation assets & automated runner
│   ├── gold_transcripts.json         # 5 hand-labelled gold transcripts (fictional, zero PII)
│   ├── verify_validity.py            # E1: 30 plans validity checker (0 violations)
│   ├── verify_differentiation.py     # E2: Pairwise elective differentiation (>= 3 courses)
│   ├── evaluate_inference.py         # E3: Skill inference Precision / Recall / F1
│   ├── verify_provenance.py          # E4: Automated 100% structural provenance check
│   ├── run_all.py                    # Runs E1–E4 and writes evaluation/reports/evaluation_report.md
│   ├── advisor_path_rubric.md        # E4: 20-path advisor evaluation template
│   └── student_survey_form.md        # E5: Zero-PII volunteer student Likert survey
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

To seed Neo4j from the mounted CSVs, run `cypher/01_schema_and_import.cypher` in Neo4j Browser.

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

Open **http://localhost:5173** (Vite automatically proxies `/api/*` to `http://127.0.0.1:8000`).

---

## REST API Contract (`/api/v1`)

| Method & Path | Description |
| :--- | :--- |
| `GET /api/v1/health` | Reasoning mode (`mock`\|`live`), component readiness (`neo4j`, `gds`, `prolog`, `sympy`, `z3`), and graph stats |
| `GET /api/v1/catalog` | Full ITS Informatics catalog (`courses`, `skills`, `professions`, `topics`, fictional `presets`) |
| `POST /api/v1/plan/generate` | Generates a constraint-valid Sem 1–8 study plan + explanations, unsat diagnostics, extended plan, and KBE trace |
| `POST /api/v1/plan/what-if` | Simulates failing/skipping courses -> blocked causal chains, graduation delay, and Before/After diff |
| `POST /api/v1/readiness/compare` | Side-by-side readiness across Data Scientist, Cybersecurity Analyst, Web Developer + E2 diff matrix |
| `GET / POST /api/v1/topics/{topic_id}/explore` | Semantic `IS_A` / `PART_OF` topic exploration with optional transcript mastery status |
| `GET /api/v1/courses/{code}/graph` | Interactive justification subgraph (`PREREQUISITE_OF`, `TEACHES_SKILL`, `REQUIRED_FOR`) with provenance |

### Layer 2 Live Engine Integration Guide (for Bara)

To plug the live Neo4j + SWI-Prolog + SymPy + Z3 engine into the existing API, UI, and E1–E4 evaluation suite with **zero frontend changes**:
1. Add `backend/app/reasoning/engine.py` exposing `HybridReasoningEngine(catalog)` implementing the 5 methods in `backend/app/providers/base.py` (`ReasoningProvider`).
2. Start the backend with `REASONING_MODE=live` (and `NEO4J_ENABLED=true` if using live Neo4j).
3. Re-run `pytest` and `python evaluation/run_all.py` to validate live results against E1–E4 automatically.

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
- **E2 Profession Differentiation:** minimum pairwise symmetric diff = **`6` courses** (Target `>= 3`, Pass)
- **E3 Skill Inference Accuracy:** Micro **Precision = `1.0000`, Recall = `1.0000`, F1 = `1.0000`** across 5 gold transcripts (Target `>= 0.85`, Pass)
- **E4 Structural Provenance:** **`45 / 45` (`100.0%`)** recommended electives return complete graph paths & provenance sources (Pass)
- **E4 Advisor Path Review & E5 Student Usefulness:** Ready for live collection via [`evaluation/advisor_path_rubric.md`](evaluation/advisor_path_rubric.md) and [`evaluation/student_survey_form.md`](evaluation/student_survey_form.md).

# Final Project Guidelines: Compliance and Documentation Consistency Report

**Assessment date:** 2026-12-16

This report compares the project guidelines with the repository documentation and implementation. It distinguishes completed work, work that exists only as a template or prepared artifact, and claims that are inconsistent across documents or scripts.

## 1. Executive Summary

The project substantially fulfills the functional and technical requirements of the final-project guidelines:

- The case domain and system objectives are documented.
- Multiple knowledge representations and a live hybrid reasoning implementation are present.
- The system has a FastAPI backend, React/Vite frontend, Neo4j integration, and Docker deployment.
- Automated evaluation evidence exists for plan validity, profession differentiation, skill inference, and structural provenance.

The most important unmet requirement is **human validation**. The academic-advisor and student-usefulness protocols are prepared, but no completed sign-off or survey result is stored in the repository. The evaluation scope is intentionally mixed: E1 and E4 automate three-profession cases, while E2 now evaluates the full eight-profession canonical dataset. Synthetic job-posting evidence remains available for three professions only.

## 2. Guideline Compliance Matrix

| Guideline component | Repository evidence | Status |
| :--- | :--- | :--- |
| 1. Introduction / domain | [FINAL_PROJECT_REPORT.md](../../FINAL_PROJECT_REPORT.md) section 1 defines the problem, knowledge-based rationale, objectives, scope, and out-of-scope boundaries. | **Met** |
| 2. Dataset / knowledge sources | The report documents ITS curriculum sources, ESCO, course learning outcomes, synthetic jobs, and the CSV samples. Files exist under `import/` and `v2/import/`. | **Met, with one limitation** |
| 3. Method | The report and code explain OWL, Neo4j/Cypher, SPARQL, SymPy CNF, SWI-Prolog FOL, Z3, and greedy fallback. | **Met** |
| 4. Implementation | FastAPI, React/Vite, Docker Compose, Neo4j, and live reasoning providers are implemented. Input-processing-output examples are documented in the final report. | **Met substantially** |
| 5. Evaluation | E1-E4 executable automated checks and reports exist. E4 human advisor review and E5 student usefulness are instrument-only and pending execution. | **Partially met** |
| Project report for all five components | [FINAL_PROJECT_REPORT.md](../../FINAL_PROJECT_REPORT.md) contains sections 1-5. | **Met** |
| Functional system demonstration | Source code and Docker instructions exist; no committed demonstration video or evidence of a deployed external demo is present. | **Met at repository level; external/demo evidence pending** |
| Knowledge representation model/structure | OWL, Neo4j, Cypher, Prolog rules, CNF, and Z3 constraints are present. | **Met** |
| Evaluation results and supporting evidence | Automated JSON/Markdown outputs, scripts, and case-study evidence exist. Human evaluation evidence does not yet exist. | **Partially met** |

## 3. Components Not Yet Fulfilled

### 3.1 Human Domain-Expert Validation — E4

[advisor_path_rubric.md](../../../evaluation/advisor_path_rubric.md) is a prepared review instrument for at least 20 recommendation paths. The repository does not include:

- Reviewer identity or role.
- Completed ratings.
- Written comments or sign-off.
- Calculated validity percentage.
- Evidence that the 80% target was achieved.

The review is planned to be conducted and recorded by the team within the next three days. Until the completed ratings and sign-off are added, the guideline's “include validation by domain experts, if applicable, or other appropriate validation methods” remains only partially fulfilled. Automated structural provenance is not a substitute for academic-domain review.

### 3.2 Student Usefulness Study — E5

[student_survey_form.md](../../../evaluation/student_survey_form.md) documents a 5-10 student protocol and Likert survey. The repository does not include completed results, aggregate statistics, or evidence that the median >= 4.0 target was reached.

The student study is planned to be conducted and recorded by the team within the next three days. Until the anonymized aggregate results are added, E5 remains pending rather than passing.

### 3.3 Live Deployment/Demonstration Evidence

The system is functional as source code and can be started with Docker, but the repository does not contain:

- A recorded system demonstration.
- A deployed public or institutional demo URL.
- A screenshot or output bundle for a complete presentation workflow.

The repository-level functional implementation is sufficient for a source-code submission, but a persistent demonstration artifact would be advisable.

### 3.4 Real and Representative Job Data

The `v2` dataset contains 30 synthetic job postings explicitly marked “NOT ACTUAL.” This is acceptable for a reproducible prototype, but it does not demonstrate validation against real market demand. The final report correctly identifies this as a limitation.

### 3.5 Presentation Artifact

The README does not list a completed presentation or slide deck as a deliverable, and no PowerPoint or PDF presentation artifact is present in the repository. The team ownership section says that slide production belongs to Bara, but the repository does not currently provide a finished slide file.

## 4. Significant Documentation and Repository Inconsistencies

### 4.1 Evaluation Metrics Cover Different Profession Subsets

**Severity: Medium**

[README.md](../../../README.md) and [FINAL_PROJECT_REPORT.md](../../FINAL_PROJECT_REPORT.md) describe eight professions and the 28-pair readiness matrix. These eight professions are now present in canonical `v2/import/`; root `import/` remains as a legacy compatibility snapshot.

The automated evaluation protocols have different coverage:

- `E1` generates 30 plans using `PROF_DS`, `PROF_CS`, and `PROF_WD`.
- `E3` evaluates skill inference without a professional target.
- `E4` checks structural provenance for those same three professions.
- `E2` compares all professions in the active runtime catalog and was rerun on canonical `v2/import/`: 8 professions, 28 pairs, minimum symmetric difference 7.
- [student_survey_form.md](../../../evaluation/student_survey_form.md) currently asks participants to compare three professions.

This is a difference in evaluation scope rather than a runtime/data inconsistency. Documentation should avoid implying that E1/E4 directly validate all eight professions. Synthetic job-posting evidence also remains limited to the three occupations represented in `job_postings.csv`.

**Status:** **Clarified** in the evaluation scripts and report. E1/E4 remain narrower by design.

### 4.2 E2 Protocol and Saved Result Scope

**Severity: Low**

[verify_differentiation.py](../../../evaluation/verify_differentiation.py) computes pairwise differences for every profession returned by the readiness endpoint. The active runtime now defaults to canonical `v2/import/`, which contains eight professions. The report's E2 matrix was rerun against that dataset on 2026-12-16. The protocol is therefore aligned, with these qualifications:

- E2 uses all 8 professions (28 pairs).
- E1 and E4 still use only Data Scientist, Cybersecurity Analyst, and Web Developer.
- The optional `DATA_DIR` override can run the E2 script against another dataset; report generation now reads active dataset metadata.

**Status:** **Corrected and verified** on canonical v2: 4 Sem 3-4 transcripts, 28 pairs each, minimum symmetric difference 7 (target >= 3).

### 4.3 Evaluation Report Ownership Metadata — Resolved

**Severity: Medium**

[evaluation_report.md](evaluation_report.md) and [FINAL_PROJECT_REPORT.md](../../FINAL_PROJECT_REPORT.md) identify Bara as the evaluation owner and Adrian as the implementation/evaluation-tooling owner. [run_all.py](../../../evaluation/run_all.py) now generates the same ownership labels.

**Status:** **Resolved**.

### 4.4 Test Ownership Comment — Resolved

**Severity: Medium**

[test_reasoning.py](../../../backend/tests/test_reasoning.py) now uses a neutral implementation description consistent with the team ownership model.

**Status:** **Resolved**.

### 4.5 Legacy and Latest Dataset Versions — Resolved

**Severity: Medium**

The repository retains root `import/` as the earlier/legacy snapshot and uses `v2/` as the latest corrected, validated knowledge base. Both now contain the same 8 professions and 78 skill-profession mappings, and their shared curriculum files are byte-identical:

- Both contain 8 professions and 78 skill-profession edges.
- `v2/import/` additionally contains synthetic job-posting data.
- `v2/import/` is the latest and enriched source for OWL and 30 synthetic jobs.
- `v2/` is the current validated dataset and should be treated as the recommended source for final project documentation and verification.

The runtime default, Docker image, and compose volume now use `v2/import/`; documentation labels root `import/` as legacy compatibility.

**Status:** **Corrected and verified**. v2 CSV validation reports 8 professions and 78 mappings.

### 4.6 Automated Test Claims — Resolved

**Severity: Medium**

The final report states that `16 / 16` automated tests passed. Static source counting confirms 16 test functions:

- 9 tests in `backend/tests/test_api.py`
- 7 tests in `backend/tests/test_reasoning.py`

The complete suite was run after switching the default catalog to canonical v2. `python -m pytest -q` completed with `16 passed in 141.33s` on 2026-12-16. The command, dataset, and result are recorded in [backend_test_execution.md](../../evaluation/reports/backend_test_execution.md).

**Status:** **Resolved and verified**.

### 4.7 E5 Instrument Scope and RQ3 Evidence are Mixed

**Severity: Medium**

The report section on student usefulness says that 5-10 volunteer students should be recruited, but no aggregate result or completed survey is included. The protocol is explicitly pending. It currently compares three professions even though the canonical system offers eight, so the resulting study will validate only the three selected careers unless its tasks are expanded.

**Status:** **Pending execution; labels corrected** to “Pending Execution” in the automated report and “Pending Human Study” in the final project report.

### 4.8 Generated and Hand-Edited Report Metadata

**Severity: Medium**

`run_all.py` now reads the active dataset path and profession count for generated report metadata. Report timestamps are generated at execution time by design. The currently committed E1/E3 values are historical; the report explicitly notes that they were not refreshed because the full Z3-backed run did not complete.

**Status:** Dataset metadata generation is dynamic; full metric refresh remains pending.

## 5. Accuracy Assessment of Existing Automated Results

| Metric | Repository claim | Evidence type | Assessment |
| :--- | :--- | :--- | :--- |
| OWL/SPARQL | 7/7 checks, 0 violations; 1,680 triples, 164 named individuals | Regenerated ontology and validation report | **PASS — v2 regenerated and all 7 checks passed on 2026-12-16** |
| E1 Plan validity | 30/30, 0 violations | `evaluation_results.json` and E1 script | **Historical automated result for 3 target professions; full runner did not complete during this refactor** |
| E2 Differentiation | Minimum symmetric diff 7 | Direct E2 run against default v2 catalog | **PASS — 4 Sem 3-4 transcripts, all 28 pairs checked on 2026-12-16** |
| E3 Skill inference | P/R/F1 1.0000 | E3 script/report | **Executed automated result; based on hand-labelled gold data** |
| E4 Structural provenance | 90/90, 100% | Direct E4 run against default v2 catalog | **PASS — 90/90 on 2026-12-16; structural check, not human advisor validity** |
| E4 Advisor validity | 80% target pending | Rubric only | **Not fulfilled** |
| E5 Student usefulness | Median 4.0 target pending | Survey only | **Not fulfilled** |
| Backend tests | 16/16 | Timestamped pytest snapshot and complete 16-test suite | **PASS — 16 passed against canonical v2 in 141.33s on 2026-12-16** |

## 6. Priority Remediation

1. Conduct and record the academic-advisor review for at least 20 paths within the planned three-day period.
2. Conduct and record the 5-10 student usefulness study within the planned three-day period.
3. Rerun E1 and E3 individually or via `run_all.py` when Z3 runtime permits, then replace historical E1/E3 snapshots.
4. Decide whether to expand the student study tasks from three to eight professions before the planned human sessions.
5. Add the presentation artifact or explicitly state that slide delivery is external to the repository.

## 7. Overall Conclusion

At the repository level, the project meets the core guideline components: domain introduction, knowledge sources, method, implementation, KR artifacts, and automated evaluation. The principal outstanding components are empirical domain-expert validation, student-usefulness validation, and finalized presentation/dissemination evidence.

The main repository versioning ambiguity is resolved: `v2/import/` is the canonical eight-profession dataset, and root `import/` is retained for compatibility. Remaining evaluation limits are that E1/E4 and the student survey focus on three professions, synthetic job evidence covers three professions, and the full Z3-backed E1-E4 runner did not complete during this refactor.

## 8. `v2/` Refactoring: Implementation and Remaining Work

### 8.1 Canonical Dataset and Compatibility Strategy — Implemented

- `v2/import/` is now the canonical/latest knowledge base.
- Root `import/` remains in place as a legacy compatibility snapshot; no destructive moves or deletions were made.
- The canonical `v2/import/` now includes all 8 professions and 78 skill-profession mappings.
- The 30 synthetic job postings remain explicitly limited to Data Scientist, Cybersecurity Analyst, and Web Developer; no job evidence was fabricated for the other five professions.
- Dataset metadata is recorded in [dataset_manifest.json](../../../v2/dataset_manifest.json).

### 8.2 Runtime and Artifact Migration — Implemented

- Local backend configuration defaults to `v2/import/`.
- Docker builds and mounts `v2/import/` as the active catalog, while preserving the `DATA_DIR` override.
- Backend catalog and health descriptions now report the configured data directory instead of hard-coding root `import/`.
- OWL and standalone Neo4j seed artifacts were regenerated from canonical v2 data.
- Validation completed: 109 courses, 8 professions, 78 profession-skill mappings; 0 prerequisite cycles; 7/7 SPARQL checks passed.
- Backend test suite passed: 16/16 against canonical v2.

### 8.3 Evaluation Migration — Partially Implemented

- `run_all.py` defaults to canonical `v2/import/` and reads the active dataset's manifest/profession count for report metadata.
- E2 was rerun against canonical v2: 4 Sem 3-4 transcripts, 28 pairs per transcript, minimum symmetric difference 7 (target >= 3).
- E4 structural provenance was rerun against canonical v2: 90/90 recommendations passed.
- The full `run_all.py` did not complete during this refactor because repeated Z3 timeouts/fallbacks made it exceed the available run window. No new E1/E3 results are claimed from that attempt.
- Existing E1/E3 result files remain the prior saved automated results; rerun these independently or retry the full suite when runtime permits.

### 8.4 Remaining Work

1. Re-run E1 and E3 individually or via `run_all.py` and update saved outputs only after successful completion.
2. Decide whether the planned student usefulness study should cover the current three selected careers or be expanded to all eight professions.
3. Keep the 5-10 student survey and 20-path advisor review marked pending until the team records actual results.
4. Consider moving the legacy snapshot under a dedicated archive path only after checking remaining external references and user workflows; it is currently retained at root to avoid breaking compatibility.

# Final Project Guidelines: Compliance and Documentation Consistency Report

**Assessment date:** 2026-12-16

This report compares the project guidelines with the repository documentation and implementation. It distinguishes completed work, work that exists only as a template or prepared artifact, and claims that are inconsistent across documents or scripts.

## 1. Executive Summary

The project substantially fulfills the functional and technical requirements of the final-project guidelines:

- The case domain and system objectives are documented.
- Multiple knowledge representations and a live hybrid reasoning implementation are present.
- The system has a FastAPI backend, React/Vite frontend, Neo4j integration, and Docker deployment.
- Automated evaluation evidence exists for plan validity, profession differentiation, skill inference, and structural provenance.

The most important unmet requirement is **human validation**. The academic-advisor and student-usefulness protocols are prepared, but no completed sign-off or survey result is stored in the repository. The project also contains several high-impact documentation inconsistencies: the evaluation suite primarily tests three professions, while the retained legacy baseline advertises eight; `v2/` is the latest and corrected three-profession dataset; and the evaluation report generator still uses an outdated team ownership label.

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

### 4.1 Dataset Scope and Profession Count Require Explicit Versioning

**Severity: High**

[README.md](../../../README.md) and [FINAL_PROJECT_REPORT.md](../../FINAL_PROJECT_REPORT.md) describe eight professions and the 28-pair readiness matrix. These eight professions belong to the legacy `import/` baseline, which remains in the repository for compatibility. The latest corrected and validated knowledge base is `v2/`; according to the team, `v2` is the current version and supersedes the earlier `import/` dataset.

The current latest `v2/import/` dataset contains three professions:

- Data Scientist
- Cybersecurity Analyst
- Web Developer

This is not inherently an incorrect dataset design. The inconsistency is that documentation does not consistently state whether a result refers to the legacy eight-profession baseline or the latest three-profession `v2` knowledge base.

The quantitative evidence also has a narrower scope:

- `E1` iterates only `PROF_DS`, `PROF_CS`, and `PROF_WD`.
- `E3` evaluates skill inference without a professional target.
- `E4` checks provenance only for the same three professions.
- [student_survey_form.md](../../../evaluation/student_survey_form.md) asks students to evaluate only those three professions.
- The latest `v2/import/professions.csv` contains only three professions.

**Required clarification:** Documentation should identify `v2/` as the latest version, `import/` as the retained compatibility/legacy baseline, and 8-profession behavior as legacy-baseline functionality unless it is explicitly reproduced against `v2/`. E1-E4 results should be identified as evidence for the three-profession quantitative scope.

**Status:** **Corrected** in repository documentation and the evaluation report scope labels.

### 4.2 E2 Protocol is Inconsistent with the Evaluation Report

**Severity: High**

[verify_differentiation.py](../../../evaluation/verify_differentiation.py) computes pairwise differences for every profession returned by the readiness endpoint. Because the normal runtime loads `import/`, the generated report can contain 28-pair matrix data for eight professions. However:

- The script's module-level documentation says the original protocol covers only Data Scientist, Cybersecurity Analyst, and Web Developer.
- E1, E3, and E4 still use only those three professions.
- The README and report describe eight-profession readiness, while the main E1/E3/E4 protocols and the latest `v2/` dataset use three professions.

The minimum difference of 7 should be presented as the result of the specified legacy-runtime/matrix protocol unless the team reruns it explicitly against the latest `v2/` scope.

**Status:** **Corrected** in [verify_differentiation.py](../../../evaluation/verify_differentiation.py), [run_all.py](../../../evaluation/run_all.py), and [evaluation_report.md](evaluation_report.md).

### 4.3 Evaluation Report Ownership Metadata is Stale

**Severity: Medium**

[evaluation_report.md](evaluation_report.md) and [FINAL_PROJECT_REPORT.md](../../FINAL_PROJECT_REPORT.md) now identify Bara as the evaluation owner and Adrian as the implementation/evaluation-tooling owner. The following source path still generates old ownership text:

- [run_all.py](../../../evaluation/run_all.py) contains `Owner: Adrian Afzal Zaidana — Layer 3: API, UI & Evaluation`.

Running `evaluation/run_all.py` will overwrite the report with stale ownership metadata.

**Required correction:** The generator should use the updated ownership split.

**Status:** **Corrected** in [run_all.py](../../../evaluation/run_all.py) and [evaluation_report.md](evaluation_report.md).

### 4.4 Test Ownership Comment is Stale

**Severity: Medium**

[test_reasoning.py](../../../backend/tests/test_reasoning.py) begins with “Unit & integration tests for Layer 2 Hybrid Reasoning Engine (Bara).” This conflicts with the updated ownership model, under which Ananda and Adrian build the reasoning implementation and Bara validates/refines it.

**Required correction:** Change the file-level description to a neutral implementation description or the agreed collaborative ownership.

**Status:** **Corrected** in [test_reasoning.py](../../../backend/tests/test_reasoning.py).

### 4.5 Legacy and Latest Dataset Versions Need Explicit Naming

**Severity: Medium**

The repository retains `import/` as the earlier/legacy baseline and provides `v2/` as the latest corrected, validated knowledge base. They have equivalent course totals in this repository, but differ materially:

- `import/` contains 8 professions and 78 skill-profession edges.
- `v2/import/` contains 3 professions and 32 skill-profession edges.
- `v2/import/` adds synthetic job-posting data.
- `v2/import/` is the latest and enriched source for OWL and 30 synthetic jobs.
- `v2/` is the current validated dataset and should be treated as the recommended source for final project documentation and verification.

This version relationship is accurate in the repository structure, but README-level summaries should explicitly label `import/` as legacy/compatibility baseline rather than describing both directories as equally current.

**Status:** **Corrected** in [README.md](../../../README.md), [FINAL_PROJECT_REPORT.md](../../FINAL_PROJECT_REPORT.md), and [v2/README.md](../../../v2/README.md).

### 4.6 Automated Test Claims Need a Clear Execution Snapshot

**Severity: Medium**

The final report states that `16 / 16` automated tests passed. Static source counting finds 16 test functions:

- 9 tests in `backend/tests/test_api.py`
- 7 tests in `backend/tests/test_reasoning.py`

However, no pytest execution was available in the current shell because pytest is not installed in the detected Python environment. The repository should preserve a timestamped test execution result or an explicit command/run log alongside the claim.

**Status:** **Corrected**. Backend dependencies were installed from `backend/requirements.txt`, and `python -m pytest -q` completed with `16 passed in 155.53s` on 2026-12-16. The evidence is recorded in [backend_test_execution.md](../../evaluation/reports/backend_test_execution.md).

### 4.7 E5 Instrument Scope and RQ3 Evidence are Mixed

**Severity: Medium**

The report section on student usefulness says that 5-10 volunteer students should be recruited, but no aggregate result or completed survey is included. The automated report marks E5 as “Template Ready,” while the final report also uses “Ready for Study.” These labels are consistent about pending work, but neither should be interpreted as an executed or passing metric.

**Status:** **Pending execution; labels corrected** to “Pending Execution” in the automated report and “Pending Human Study” in the final project report.

### 4.8 Generated and Hand-Edited Report Metadata May Drift

**Severity: Medium**

The evaluation report can be regenerated by `run_all.py`, but ownership and timestamps can be overwritten without a synchronized source. The team ownership, report, and evaluation generator currently need to share one consistent source or naming convention.

**Status:** **Partially corrected** because ownership metadata is now synchronized in `run_all.py` and the report. Timestamp synchronization remains normal generator behavior and is not a defect.

## 5. Accuracy Assessment of Existing Automated Results

| Metric | Repository claim | Evidence type | Assessment |
| :--- | :--- | :--- | :--- |
| OWL/SPARQL | 7/7 checks, 0 violations | Validation report and ontology artifacts | **Credible, but rerun evidence should be timestamped** |
| E1 Plan validity | 30/30, 0 violations | `evaluation_results.json` and E1 script | **Executable automated result for 3 professions** |
| E2 Differentiation | Minimum symmetric diff 7 | E2 script/report | **Executable automated result for the legacy-runtime matrix; latest-`v2` scope must be stated separately** |
| E3 Skill inference | P/R/F1 1.0000 | E3 script/report | **Executed automated result; based on hand-labelled gold data** |
| E4 Structural provenance | 90/90, 100% | E4 script/report | **Executed structural check, not human advisor validity** |
| E4 Advisor validity | 80% target pending | Rubric only | **Not fulfilled** |
| E5 Student usefulness | Median 4.0 target pending | Survey only | **Not fulfilled** |
| Backend tests | 16/16 claimed | Timestamped pytest snapshot and complete 16-test suite | **PASS — 16 passed in 155.53s on 2026-12-16** |

## 6. Priority Remediation

1. Conduct and record the academic-advisor review for at least 20 paths within the planned three-day period.
2. Conduct and record the 5-10 student usefulness study within the planned three-day period.
3. Update `evaluation/run_all.py` with current team ownership and run it once, so the generated report does not revert stale metadata.
4. Define and document the exact professional scope for each result: legacy baseline/UI (8 professions), latest `v2` dataset (3 professions), or quantitative E1-E4 protocol (3 professions).
5. Add an explicit “legacy baseline vs latest v2” label in README and final-project report section 2.
6. Preserve a timestamped pytest execution result in `evaluation/reports/`.
7. Update stale test and documentation ownership text.
8. Add the presentation artifact or explicitly state that slide delivery is external to the repository.

## 7. Overall Conclusion

At the repository level, the project meets the core guideline components: domain introduction, knowledge sources, method, implementation, KR artifacts, and automated evaluation. The principal outstanding components are empirical domain-expert validation, student-usefulness validation, and finalized presentation/dissemination evidence.

The strongest documentation risk is version and scope ambiguity. The repository retains an eight-profession legacy baseline in `import/` and uses `v2/` as the latest corrected three-profession knowledge base. The final report should clearly label each result with its dataset version and profession scope instead of presenting legacy and latest behavior as if they were the same baseline.

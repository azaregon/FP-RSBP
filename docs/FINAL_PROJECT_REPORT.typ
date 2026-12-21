// Final Project Report — Study Path Planner

#let title = "Study Path Planner"
#let subtitle = "A Hybrid Knowledge-Based Academic Planning System for ITS Informatics"
#let team = (
  (nrp: "5025241142", name: "Ananda Aryasatya Z. A.", role: "Layer 1 Lead Builder — Knowledge Acquisition, OWL Ontology, SPARQL Validation, Neo4j Knowledge Base"),
  (nrp: "5025241151", name: "Adrian Afzal Zaidana", role: "Layer 2–3 Lead Builder — Hybrid Reasoning, API Contract, FastAPI Backend, Web UI, Docker"),
  (nrp: "5025241144", name: "Bara Semangat R.", role: "Project Controller, Validator & Refiner — Quality Control, Evaluation, Report, Presentation, Repository Documentation"),
)

// ---------------- Global styling ----------------
// Keep draft=true until every image below has been added under report-assets/.
#let draft = false
#let report-image(file, caption, width: 90%) = figure(
  if draft {
    rect(width: 100%, inset: 12pt, stroke: (dash: "dashed", paint: gray))[
      #align(center)[#text(fill: gray, size: 9pt)[ADD IMAGE: #file]]
    ]
  } else {
    image(file, width: width)
  },
  kind: image,
  caption: caption,
)

#let flowbox(body) = rect(
  width: 100%,
  inset: 8pt,
  stroke: 0.7pt + gray,
)[#align(center)[#body]]

#set document(title: title, author: team.map(member => member.name))
#set page(paper: "a4", margin: (x: 3cm, y: 3cm))
#set text(lang: "en", size: 10.5pt, hyphenate: true)
#set par(justify: true, leading: 0.62em, spacing: 0.9em)

// Headings
#set heading(numbering: "1.1.")
#show heading: set block(above: 1.5em, below: 0.9em)
#show heading.where(level: 1): set text(size: 14pt)
#show heading.where(level: 1): set block(above: 2em, below: 1em)
#show heading.where(level: 2): set text(size: 12pt)
#show heading.where(level: 3): set text(size: 11pt)

// Lists
#set list(indent: 0.8em, body-indent: 0.6em, spacing: 0.7em)
#set enum(indent: 0.8em, body-indent: 0.6em, spacing: 0.7em)

// Figures and tables
#set figure(supplement: "Figure")
#show figure.where(kind: table): set figure(supplement: "Table")
#show figure.where(kind: table): set figure.caption(position: top)
#show figure.where(kind: table): set block(breakable: true)
#show figure: set block(above: 1.4em, below: 1.4em)
#show figure.caption: set text(size: 9pt)
#show figure.caption: set par(justify: false)

#set table(
  inset: (x: 6pt, y: 5pt),
  align: left + horizon,
  stroke: 0.5pt + luma(140),
  fill: (_, row) => if row == 0 { luma(236) },
)
#show table: set text(size: 9pt)
#show table: set par(justify: false)

// Inline code: soft background, and allow line breaks after "/" and "_"
// so long paths do not overflow the margin.
#show raw.where(block: false): it => highlight(
  fill: luma(238),
  extent: 1pt,
  text(
    size: 0.95em,
    it.text.replace("/", "/\u{200B}").replace("_", "_\u{200B}"),
  ),
)

#set math.equation(numbering: none)

// ---------------- Cover ----------------
#set page(numbering: none)

#align(center)[
  #v(0.8cm)
  #image("LAMBANG ITS.png", height: 5cm)
  #v(1cm)
  #text(size: 13pt, weight: "bold")[FINAL PROJECT REPORT]
  #v(0.4cm)
  #text(size: 23pt, weight: "bold")[#title]
  #v(-0.1cm)
  #text(size: 13pt)[#subtitle]
  #v(0.8cm)
  Knowledge-Based System Engineering /_ Rekayasa Sistem Berbasis Pengetahuan_ (KBSE / RSBP) \
  Class D
  #v(1cm)
]

#table(
  columns: (auto, 1.15fr, 2.8fr),
  table.header([*NRP*], [*Team member*], [*Contribution*]),
  ..team.map(m => (m.nrp, m.name, m.role)).flatten(),
)

#align(center)[
  #v(0.6cm)
  #link("https://github.com/azaregon/FP-RSBP")[Repository: #underline[*github.com/azaregon/FP-RSBP*]]
]

#v(1fr)

#align(center)[
  #text(weight: "bold")[
    Department of Informatics \
    Institut Teknologi Sepuluh Nopember (ITS) \
    Surabaya · 2026
  ]
]

#pagebreak()

// ---------------- Contents ----------------
#set page(
  numbering: "i",
  header: context {
    set text(size: 8.5pt, fill: gray)
    stack(
      spacing: 5pt,
      grid(columns: (1fr, auto), [#title], [KBE / RSBP]),
      line(length: 100%, stroke: 0.4pt + gray),
    )
  },
)
#counter(page).update(1)

#show outline.entry.where(level: 1): set text(weight: "bold")
#show outline.entry.where(level: 1): set block(above: 1em)
#outline(title: [Contents], indent: 1.5em, depth: 3)

#pagebreak()

// ---------------- Main report ----------------
#set page(numbering: "1")
#counter(page).update(1)

= Introduction to the Case Study / Domain

== Problem, Domain, and Background

Undergraduate students in the *Bachelor of Informatics Program (ITS Curriculum 2023)* must navigate an eight-semester curriculum spanning core and elective courses. The curriculum has multi-semester prerequisite chains, odd/even (*Ganjil/Genap*) term offerings, per-semester credit (SKS) caps of `20–24 SKS`, and administrative milestone gates such as `min_semester >= 4` for *Kerja Praktik* and `min_credits >= 120` for *Proposal Tugas Akhir*.

Academic planning has three recurring challenges:

+ *Hidden prerequisite chains:* Curriculum handbooks list immediate prerequisites as flat tables. Students may not see the multi-hop dependency chain required to unlock a later course, for example `EF234102 -> EF234203 -> EF234202 -> EF234303 -> EF234502`.
+ *No explicit career–curriculum mapping:* Occupational roles describe skills while curriculum handbooks list courses. Without an explicit mapping between course learning outcomes and occupational skill taxonomies, elective choices can rely on word of mouth rather than identified skill gaps.
+ *Late failure surprises:* Failing a high-centrality course such as *Aljabar Linier* or *Jaringan Komputer* can block downstream courses and extend graduation beyond Semester 8, sometimes only becoming apparent at registration. The repository's example identifies 11 downstream courses blocked by failing `EF234303 Jaringan Komputer`.

== Why a Knowledge-Based Approach Is Suitable

Academic planning is a symbolic, rule-governed, constraint-satisfaction, and explanation-critical domain rather than a purely statistical prediction problem.

- *Constraint checking:* Symbolic reasoning checks prerequisites, term parity, and credit caps, and can produce an unsatisfiable core when a schedule cannot fit the requested horizon.
- *Explainability and provenance metadata:* The system returns graph paths and source labels for recommendations. The current CSVs do not preserve a citation for every course–skill or skill–profession mapping; some displayed labels are generated defaults rather than independently verified row-level citations (see Section 2.1).
- *What-if reasoning:* Prerequisite-graph traversal and re-solving under simulated failures support causal analysis without relying on historical failure training data.

== Objectives and Scope

The project objectives are:

+ *Model (RQ1):* Represent courses, prerequisites, skills, topics, and professions using an OWL 2 ontology and knowledge graph, with SPARQL validation.
+ *Plan and personalize (RQ2):* Produce a personalized semester-by-semester study plan from a structured transcript and target profession or interest topic, respecting academic constraints.
+ *Explain and simulate (RQ3):* Provide graph-path explanations with provenance metadata and interactive what-if failure/skip simulations.

*In scope:* ITS Informatics undergraduate curriculum for Semesters 1–8 and eight target professions: Data Scientist, Cybersecurity Analyst, Web Developer, AI & Computer Vision Engineer, Network & Distributed Systems Engineer, Mobile Application Developer, IT Governance & Systems Auditor, and Simulation & Modeling Engineer. The system supports career-targeted planning and interest-topic exploration; optional 70/30 hybrid secondary tracks and multi-track pivot detection; dual-grade semantics (`>= C` unlocks prerequisites, `>= B` grants skill mastery, and C–BC can be flagged as weak skills); in-progress courses; and retakes/downstream blocking for D/E grades. Academic controls include current semester, target graduation horizon, per-semester SKS caps, unavailable offerings, IPS-based What-If credit-cap penalties, final-year co-requisite waivers with advisor warnings, total/elective SKS quotas, `finish_fast`/`balanced`/`light_final_year` workload strategies, pinned/excluded courses, internship semester caps, and maximum heavy courses per semester.

*Out of scope:* Direct SIAKAD integration, persistent storage of real student PII, free-text CV/PDF parsing, salary forecasting, hourly room timetabling, and cross-program MBKM courses.

= Dataset / Knowledge Sources

== Knowledge Acquisition Sources

The knowledge base is assembled using the sources below. Project documentation identifies the source categories and intended extraction, but does not preserve a row-by-row extraction audit for every relationship.

The documented source map identifies the ITS Curriculum 2023 / BIP handbook and Study Map for curriculum records, official ESCO identifiers and labels for skills and occupations, and course syllabi / learning outcomes for course-to-skill links. Three sets of ten explicitly synthetic postings provide job-demand counts for only three professions. Fictional personas and hand-labelled gold transcripts are used for testing rather than real student records. These source categories do not independently verify the provenance of every CSV row.

#figure(
  table(
    columns: (1.2fr, 2.4fr, 1.3fr),
    table.header([*Source*], [*Knowledge used*], [*Entities / relations*]),
    [ITS Curriculum 2023], [Course codes, titles, credits, default semesters, core/elective types, prerequisite pairs, and administrative gates (`min_semester`, `min_credits`)], [`Course`, `PREREQUISITE_OF`, `COVERS`],
    [ESCO v1.2.1 (European Commission)], [Official skill UUID URIs, `pref_label`, `alt_labels`, occupational codes for eight professions, and essential/optional mappings], [`Skill`, `Profession`, `REQUIRED_FOR`],
    [Course syllabi (RPS / learning outcomes)], [Course-to-skill mappings used by the project], [`TEACHES_SKILL`],
    [Synthetic job postings], [Ten postings each for Data Scientist, Cybersecurity Analyst, and Web Developer (`is_actual=false`)], [`JobPosting`, `REQUIRES_SKILL`, `FOR_PROFESSION`],
    [Fictional test personas], [Anonymized Rani, Budi, and Sari transcripts plus five hand-labelled gold transcripts], [`PASSED`, `FAILED`],
  ),
  kind: table,
  caption: [Knowledge sources and the entities or relationships they support.],
)

*Provenance limitation:* `v2/import/teaches_skill.csv` stores only `course_code,skill_id`; it has no `level`, `source`, or `advisor_reviewed` columns. The catalog loader supplies `practised`, a generated RPS label, and `advisor_reviewed=true` when those values are absent. The canonical CSV therefore does not distinguish introduced/practised/mastered mappings; these defaults do not prove that each RPS was checked or approved by an advisor. Likewise, `required_for.csv` stores skill, profession, importance, and weight, but not a row-level citation. Synthetic job-demand observations cover only three of the eight professions; weights for the other five are not supported by these postings. Structural path output and E4 therefore measure metadata completeness, not independent source verification or expert approval.


#report-image(
  "report-assets/ontology-model.png",
  [Protégé view of the OWL classes and key course, prerequisite, skill, topic, and profession relationships.],
  width: 100%,
) <fig-ontology-model>

== Repository Dataset Versions

`v2/` is the latest corrected and validated knowledge base and the default local and Docker runtime dataset. Root `import/` is retained as a legacy compatibility snapshot. The backend loads its data dynamically through `DATA_DIR`; point `DATA_DIR` to root `import/` only when intentionally testing the legacy dataset.

#figure(
  table(
    columns: (1.1fr, 1.5fr, 1.5fr),
    table.header([*Metric*], [*Legacy `import/`*], [*Canonical `v2/import/`*]),
    [Courses], [109: 49 core, 60 elective; administrative gates included], [109: 49 core, 60 elective; administrative gates included],
    [Prerequisite edges], [49: 48 Peta Studi tree edges + `EF234702 -> EF234801`; DAG, zero cycles], [49: same validated edges; DAG, zero cycles],
    [Skills], [38 ESCO v1.2.1 UUID skills (`SK01–SK38`), preferred and alternative labels], [38 official ESCO v1.2.1 UUID skills, preferred and alternative labels],
    [Topics], [9: NETICS, NCC, AP, IIM, SE, ICV, AMC, GIGA, GENERAL], [9: same topic set],
    [Professions], [8: DS, CS, WD, AI, NC, ME, IT, SM], [8: same profession set],
    [Skill–profession edges], [78], [78],
    [Course–skill edges], [121; every course teaches at least one skill], [121; every course teaches at least one skill],
    [Course–topic edges], [109; exactly one topic per course], [109; exactly one topic per course],
    [Synthetic job postings], [—], [30; 180 `REQUIRES_SKILL` and 30 `FOR_PROFESSION` edges],
    [OWL / SPARQL], [—], [1,680 triples, 164 named individuals; 7/7 checks, zero violations],
  ),
  kind: table,
  caption: [Dataset version comparison.],
)

== Representative Data Samples

- `v2/import/courses.csv`: `EF234406,Pembelajaran Mesin,3,4,core,0,0`; `EF234518,Penambangan Data,3,5,elective,0,0`.
- `v2/import/prerequisites.csv`: `EF234104,EF234301,D,AND` (Sistem Basis Data → Pemrograman Web); `ER234301,ER234402,D,AND` (Perancangan Perangkat Lunak → Konstruksi Perangkat Lunak).
- `v2/import/teaches_skill.csv`: `EF234406,SK06`; `EF234518,SK08`.
- `v2/import/required_for.csv`: `SK06,PROF_DS,essential,1.0`; `SK08,PROF_DS,essential,0.95`.
- Administrative gates: `EF234603` (*Kerja Praktik*) has `min_semester=4`; `EF234702` (*Proposal Tugas Akhir*) has `min_credits=120`.

= Method

== Knowledge Representations and Rationale

Each knowledge representation has a distinct role in the hybrid architecture:

- *OWL 2 ontology (Protégé):* `v2/ontology/study_path.owl` defines a formal TBox for `Course`, disjoint `CoreCourse`/`Elective`, `Skill`, `Topic`, and `Profession`; transitive properties for `prerequisiteOf` and `subTopicOf`; inverse, domain, and range axioms; and ABox individuals. It contains 1,680 triples and 164 named individuals.
- *SPARQL validation gate:* `v2/sparql/consistency_checks.rq` and `run_sparql_checks.py` run checks `CHECK_A`–`CHECK_G` for labels, domain/range, disjointness, unique course subtype, ESCO URI completeness, DAG acyclicity, and non-empty skill/topic links. The recorded result is zero violations.
- *Knowledge graph (Neo4j + Cypher + GDS):* `v2/cypher/01_schema_and_import.cypher`, `v2/cypher/02_core_queries_and_validation.cypher`, and `backend/app/reasoning/neo4j_client.py` support optional live queries: prerequisite closure (Q1), earliest semester using GDS longest path or Cypher path length (Q2), grade-aware skill gaps (Q3), provenance paths (Q4), bottleneck/failure cascades (Q5), and topic traversal (Q6). The backend otherwise uses an in-memory DAG fallback for graph analytics.
- *Propositional logic (SymPy CNF):* `backend/app/reasoning/prereq_cnf.py` converts compound prerequisites such as `EF234101 & (EF234202 | EF234203)` to canonical CNF clauses shared by Prolog and Z3.
- *First-Order Logic (SWI-Prolog):* `backend/app/reasoning/rules.pl` and `prolog_engine.py` derive `has_skill/3`, `weak_skill/6`, `eligible/3`, `gap/4`, `recommend/6`, and `blocked/3`, applying the dual-grade policy (`pass_threshold >= C`, `skill_threshold >= B`). A Python fallback is used if native SWI-Prolog is unavailable.
- *Constraint solving (Z3 MaxSMT + unsat core):* `backend/app/reasoning/planner_z3.py` uses pseudo-Boolean constraints (`PbLe`, `PbEq`, `PbGe`) and WMaxSAT soft constraints to enforce prerequisite logic, odd/even terms, SKS caps, earliest semester, and `min_credits`. A greedy topological fallback handles timeout/cut cases (the configured timeout is 5,000 ms).

== Reasoning and Knowledge-Processing Pipeline

+ Student transcript, target, and academic constraints enter the system.
+ Course prerequisites are normalized into CNF; FOL rules derive skill mastery, weak skills, gaps, and blocked courses.
+ Optional Neo4j/Cypher/GDS analytics operate on the v2 graph when enabled and seeded; otherwise graph analytics use the in-memory DAG.
+ Z3 builds and optimizes the semester plan under prerequisite, term-parity, SKS, and administrative constraints.
+ The system returns an explained plan, readiness information, and what-if schedule differences. A greedy planner can provide a fallback if Z3 times out or is cut.

#import "@preview/fletcher:0.5.8": diagram, node, edge

#figure(
  layout(size => {
    set text(size: 8pt)
    let d = diagram(
      node-stroke: 0.7pt,
      node-corner-radius: 3pt,
      node-inset: 6pt,
      node-fill: luma(97%),
      spacing: (5mm, 2mm),
      edge-stroke: 0.7pt,
      mark-scale: 80%,

      // Input
      node((0, 0), [*Student Input* \ Transcript, SKS caps, target], name: <in>),
      node((2, 0), [*OWL + SPARQL gate* \ `v2/import/*.csv` → Neo4j \ (when enabled)], name: <kb>),

      // Processing
      node((1, 1), [*SymPy CNF parser* \ Boolean prereqs → CNF clauses], name: <cnf>),
      node((3, 1), [*Neo4j Cypher & GDS* \ Q1–Q6 (optional)], name: <gds>, stroke: (dash: "dashed", thickness: 0.7pt)),
      node((0, 2), [*FOL rules* \ SWI-Prolog / Python fallback], name: <prolog>),

      // Planner
      node((1.5, 3), [*Z3 MaxSMT packer* \ PB SKS caps + CNF prereqs \ + Ganjil/Genap + unsat core], name: <z3>, fill: rgb("#dbe8f7")),

      // Output
      node((0, 4), [*Greedy topological fallback*], name: <fb>),
      node((1.5, 5), [*Explained study plan* \ Sem 1–8 (+Extended), graph paths, \ readiness & What-If diff], name: <out>, fill: rgb("#dff0d8")),

      // Edges
      edge(<in>, <prolog>, "-|>"),
      edge(<kb>, <cnf>, "-|>"),
      edge(<kb>, <gds>, "-|>"),
      edge(<cnf>, <prolog>, "-|>"),
      edge(<cnf>, <z3>, "-|>"),
      edge(<gds>, <z3>, "-|>", stroke: (dash: "dashed", thickness: 0.7pt)),
      edge(<prolog>, <z3>, "-|>"),
      edge(<z3>, <fb>, "-|>", label: [timeout / cut], label-side: left),
      edge(<z3>, <out>, "-|>"),
      edge(<fb>, <out>, "-|>"),
    )
    // Skala agar tepat selebar area teks
    let factor = size.width / measure(d).width
    scale(factor * 125%, d, reflow: true)
  }),
  caption: [Processing pipeline. Neo4j/GDS analytics are optional (dashed); the recorded case studies used the in-memory DAG fallback.],
) <fig-processing-pipeline>

== Skill Weighting, Elective Utility, and Z3

#block(sticky: true)[The documented combined skill weight is:]

$ "combined_weight"(K, J) = 0.6 dot W_"esco" (K, J) + 0.4 dot "job_freq_count"(K, J) / 10 $

Here, the ESCO contribution $W_"esco"$ is `1.0` for essential skills and `0.5` for optional skills. Elective utility is:

$ "utility"(C, J, S) = sum_(K in "gap"(S, J) inter "teaches"(C)) "combined_weight"(K, J) dot L(C, K) $

The teaching-level factor $L(C, K)$ is `1.0` (mastered), `0.75` (practised), or `0.5` (introduced), with an additional `0.25 ×` specialization tie-breaker for career electives reinforcing already-mastered required skills. The canonical `teaches_skill.csv` does not store teaching levels, so the current loader applies its `practised` default.

The Z3 planning process has three phases:

+ *SAT feasibility:* Boolean variables assign courses to valid semesters. The model prunes by earliest semester, administrative minimum semester, and odd/even parity; encodes CNF prerequisite implications; and enforces cumulative credit requirements (`PbGe`) and semester SKS caps (`PbLe`).
+ *Minimum-horizon search:* Incrementally tightens the graduation horizon with solver `push()`/`pop()` to find the earliest feasible completion.
+ *WMaxSAT placement polish:* Uses `z3.Optimize()` soft constraints to prioritize retakes and high-centrality bottlenecks in earlier semesters.

When the target horizon is infeasible, tracked constraints (`cap_sem_*`, `term_*`, `prereq_*`, `req_core_*`, `req_retake_*`) support an unsatisfiable-core explanation and an extended-horizon preview.

The exposed `solve_time_ms` measures the full reasoning-engine request, not just SAT feasibility. The recorded case studies took about `3.19s` and `18.22s`.

= Implementation

== System Architecture and Technology Stack

- *Backend:* Python 3.12 in Docker, FastAPI, Pydantic v2, `ReasoningProvider`, `HybridReasoningEngine`, Neo4j driver, SymPy, Z3, and SWI-Prolog. Native SWI-Prolog is bundled in Docker; developer systems without it use the Python fallback.
- *Frontend:* React 18, Vite, TypeScript, Tailwind CSS, and React Flow, organized as a desktop sidebar workspace with a `256px` sidebar and fluid canvas up to `1440px`, using IBM Plex Sans and IBM Plex Mono.
  + *Transcript and Goal Builder (`TranscriptForm.tsx`):* Rani/Budi/Sari presets, searchable semester-grouped course ledger, grade pills, profession/topic selector, religion selector, semester SKS caps, and academic policy controls.
  + *Study Plan Board (`SemesterBoard.tsx`):* Four-part summary for readiness/holds, skill gaps, blocked downstream courses, and graduation horizon; expandable Z3 unsat-core remediation with one-click actions; reviewable C–BC weak-skill strip; semester timeline with Explain/Fail/Skip actions.
  + *Explanation Drawer (`ExplanationDrawer.tsx`):* Interactive prerequisite → course → skill → profession graph with clickable source labels; reasoning trace for FOL derivations, SymPy CNF clauses, Cypher queries, and solver runtime.
  + *Career Readiness Comparison (`ReadinessCompare.tsx`):* Side-by-side readiness cards for all eight professions and the 28-pair E2 elective differentiation matrix.
  + *What-If Simulator (`WhatIfSimulator.tsx`):* Failure/skip cascade, graduation impact, blocked causal chains, before/after schedule diff, and revised timeline.
  + *Topic Explorer (`TopicExplorer.tsx`):* `IS_A` / `PART_OF` topic hierarchy with skill mastery and prerequisite depth.
- *Deployment:* Docker Compose bundles Neo4j 5.25 with GDS, the FastAPI backend, and the frontend served through Nginx with an `/api` reverse proxy. Compose mounts canonical v2 data and Cypher directories into Neo4j. Neo4j integration in the backend is disabled by default; it can be enabled after graph seeding with `NEO4J_ENABLED=true`.

#report-image(
  "report-assets/study-plan-board.png",
  [Study Plan Board showing an example transcript result, readiness, course schedule, and constraints.],
  width: 100%,
) <fig-study-plan-board>

== Concrete Input, Processing, and Output Examples

The examples below were generated with `REASONING_MODE=live` using `HybridReasoningEngine`. The recorded run used the Python FOL and in-memory graph fallbacks, not native SWI-Prolog or live Neo4j/GDS. The full log is in `evaluation/reports/case_study_evidence.md`.

=== Example A — Rani: Failed Linear Algebra

- *Input:* `current_semester=3`, target `PROF_DS` (Data Scientist), maximum 24 SKS. The ten-course transcript has nine passes: ` Dasar Pemrograman` (A), `SM234101 Kalkulus 1` (AB), `SM234201 Kalkulus 2` (B), ` Struktur Data` (A), `EF234104 Sistem Basis Data` (A), `EF234305 Matematika Diskrit` (AB), `Probabilitas dan Statistik` (A), `EF234404 Manajemen Basis Data` (AB), and `EK234201 Konsep Kecerdasan Artifisial` (B); `EF234103 Aljabar Linier` is failed (E).
- *Processing:* The FOL trace inferred Python, Statistics, Algebra, Algorithms, and SQL as held skills. Gaps included Machine Learning, Data Mining, Deep Learning, Big Data Analysis, NLP, Cloud Technologies, and Computer Vision. `EF234204 Komputasi Numerik` was identified as downstream of the failed course. Sample CNF clauses included `CNF(EF234204): EF234103`. The Z3 unsat core within Semester 8 was `prereq_EF234202_0`, `prereq_EF234303_0`, `prereq_EF234502_0`, `req_core_EF234502`, `term_EF234303`, and `term_EF234502`. End-to-end reasoning time was `3186.26 ms`.
- *Output:* Extended plan, Semesters 4–10, status `extended`, with readiness increasing from `45.7%` to `64.4%`. The retake of Linear Algebra is scheduled in Semester 5 before Numerical Computation in Semester 8. Machine Learning is scheduled in Semester 4; Data Mining is recommended in Semester 5 with utility `0.71`. Only the selected Agama Islam course is included among the six mutually exclusive religion courses.

#pagebreak()

#figure(
  table(
    columns: (auto, auto, auto, 1fr),
    align: (center + horizon, center + horizon, center + horizon, left + horizon),
    table.header([*Semester*], [*Term*], [*SKS*], [*Key scheduled courses*]),
    [4], [Genap], [11/24], [`EF234405`, `EF234406`, `EF234605`, `UG234915`],
    [5], [Ganjil], [21/24], [`EF234103` retake, `EF234102`, `EF234301`, `EF234304`, `EF234307`, `UG234911`, `UG234912`, `EF234518` elective],
    [6], [Genap], [14/24], [`EE234101`, `EF234202`, `EF234603`, `UG234901`, `UG234913`],
    [7], [Ganjil], [24/24], [`EF234302`, `EF234303`, `EF234503`, `EF234701`, `EF234707`, `EF234519`, `EF234710`, `EF234726`],
    [8], [Genap], [20/24], [`EF234203`, `EF234204`, `EF234601`, `EF234602`, `ER234301`, `UG234914`, `EF234617`],
    [9], [Ganjil], [17/24], [`EF234501`, `EF234502`, `EF234504`, `EF234505`, `EF234702`, `UG234916`],
    [10], [Genap], [10/24], [`EF234401`, `EF234403`, `EF234801`],
  ),
  kind: table,
  caption: [Rani's extended schedule (course codes shown; recommended electives are included).],
)

The explanation identifies `EF234406 Pembelajaran Mesin` as a required core course that also builds a Data Scientist skill. `EF234518 Penambangan Data` is recommended because its utility is `0.71` and its mapped Data Mining skill contributes to the target profession. The plan schedules `EF234702 Proposal Tugas Akhir` in Semester 9 before `EF234801 Tugas Akhir` in Semester 10.

#report-image(
  "report-assets/reasoning-explanation.png",
  [Explanation Drawer showing the course-to-skill-to-profession graph and its provenance metadata.],
  width: 100%,
) <fig-reasoning-explanation>

#report-image(
  "report-assets/reasoning-trace.png",
  [Reasoning trace tab showing the actual FOL, CNF, graph mode, and solver details for the selected course.],
  width: 100%,
) <fig-reasoning-trace>

=== Example B — Dual-Grade Boundary

- *Input:* Semester 2 transcript includes `EF234101 (C)`, `EF234201 (BC)`, and `EF234103 (B)`; pass threshold is C and skill threshold is B.
- *Processing and output:* Algebra is mastered at `>= B`; Python is a weak/reviewable skill at C and Algorithms at BC. Neither `EF234101` nor `EF234201` is forced into a retake. Downstream courses `EF234302` (*Pemrograman Berorientasi Objek*) and `EK234201` (*Konsep Kecerdasan Artifisial*) are unlocked and scheduled in Semester 3.

=== Example C — What-If Failure Cascade

- *Input:* Budi, Semester 4, Cybersecurity Analyst, with passed `EF234101`, `EF234203`, `EF234102`, `EF234201`, `EF234202`, and `EF234303`; simulate failing `EF234303 Jaringan Komputer`.
- *Processing and output:* The system identifies eight blocked downstream courses: `EF234401`, `EF234502`, `EF234506`, `EF234507`, `EF234604`, `EF234606`, `EF234625`, and `EF234705`. Example causal chains include `EF234303 -> EF234401 -> EF234705` and `EF234303 -> EF234502`. It recomputes the plan, delaying several courses and moving `UG234914` earlier; the graduation horizon remains Semester 12 (`+0` semesters). End-to-end reasoning time was `18220.29 ms`.

#report-image(
  "report-assets/what-if-failure-simulation.png",
  [What-If Simulator before/after view showing a simulated course failure, blocked causal chains, and revised schedule.],
  width: 90%,
) <fig-what-if-simulation>

= Evaluation

== Test-Case Design and Domain Coverage

- *Five gold transcripts (`evaluation/gold_transcripts.json`):* `GOLD_01` is a Semester 3 Data Scientist with failed Linear Algebra; `GOLD_02` and `GOLD_03` cover Semester 4 Cybersecurity and Web Developer foundations; `GOLD_04` tests the C/BC versus B/D dual-grade boundary; and `GOLD_05` is an advanced multi-domain student.
- *Thirty what-if scenarios:* Five transcripts × three professions × two fail/skip events, covering prerequisite DAG ordering, odd/even parity, SKS caps, retake priority, and extended-horizon overflow.
- *Sixteen automated pytest tests (`backend/tests/test_api.py`, `test_reasoning.py`):* Verify all seven REST endpoints, compound CNF and injection safety, FOL dual-grade rules, graph analytics and Q1 closure through the Neo4j client (in-memory fallback in the default test configuration), Z3 unsat-core extraction, greedy fallback, mutual exclusivity of the six religion courses, and compatibility with v2 (109 courses, 38 ESCO skills, 30 job postings, `min_semester=4`, and `min_credits=120`).

== Summary of Evaluation Results

#figure(
  table(
    columns: (1.15fr, 1.8fr, 2.5fr, 1fr),
    table.header([*Measure / RQ*], [*Protocol and evidence*], [*Result*], [*Target / status*]),
    [OWL / SPARQL (RQ1)], [Seven checks on `v2/ontology/study_path.owl`], [7/7 checks, zero violations; 1,680 triples, 164 named individuals, zero cycles], [Zero violations; PASS],
    [E1 — Plan validity (RQ2)], [30 Z3 plans (`evaluation/verify_validity.py`)], [Saved prior run: 30/30 valid, zero violations; not rerun in v2 refresh], [Zero violations; prior-run PASS],
    [E2 — Differentiation (RQ2)], [Pairwise elective difference on Semester 3–4 transcripts (`evaluation/verify_differentiation.py`)], [Rerun on v2: 28 pairs per transcript across eight professions; minimum difference 7 courses], [>=3 courses; v2 PASS],
    [E3 — Skill inference (RQ1)], [Five hand-labelled gold transcripts (`evaluation/evaluate_inference.py`)], [Saved prior run: micro/macro precision, recall, and F1 = 1.0000; 5/5 weak-skill exact match; not rerun in v2 refresh], [>=0.85 F1; prior-run PASS],
    [E4 — Structural provenance (RQ3)], [90 placements across 15 plans (`evaluation/verify_provenance.py`)], [Rerun on v2: 90/90 with non-empty paths and source labels; does not validate citations or expert approval], [100% metadata completeness; structural PASS],
    [E4 — Advisor path review (RQ3)], [Domain expert review of at least 20 paths (`evaluation/advisor_path_rubric.md`)], [Instrument and paths prepared; human execution pending], [>=80% valid; pending],
    [E5 — Student usefulness (RQ3)], [5–10 students, six 1–5 Likert items, zero PII (`evaluation/student_survey_form.md`)], [Session protocol and survey prepared; study pending], [Median >=4.0; pending],
    [Backend test suite], [Pytest (`backend/tests/test_api.py`, `test_reasoning.py`)], [16/16 passed in 141.33s against canonical v2 on 2026-12-16], [100%; PASS],
  ),
  kind: table,
  caption: [Evaluation results and freshness.],
)

#report-image(
  "report-assets/sparql-consistency-results.png",
  [SPARQL consistency report showing the seven checks and zero violations. Capture the canonical v2 validation output.],
  width: 90%,
) <fig-sparql-results>

#report-image(
  "report-assets/backend-test-results.png",
  [Backend test execution summary showing the run date, dataset version, and 16 passing tests.],
  width: 90%,
) <fig-backend-test-results>

Detailed evidence is recorded in `evaluation/reports/evaluation_report.md`, `evaluation/reports/evaluation_results.json`, and `evaluation/reports/backend_test_execution.md`. E2 and structural E4 were rerun against canonical v2 on 2026-12-16. The full Z3-backed runner did not complete during the refresh, so E1 and E3 retain their prior saved results and are not presented as newly verified v2 results. The planned advisor review and student usefulness study remain pending.

== Results, Limitations, and Possible Improvements

*Strengths demonstrated:*

+ Switching from `MockReasoningProvider` to `HybridReasoningEngine` (SymPy, Prolog/FOL, and Z3) required zero frontend modifications, demonstrating separation between provider and UI.
+ Z3's `unsat_core()` identified the prerequisite and odd/even chain `EF234102 -> EF234203 -> EF234202 -> EF234303` that prevents Rani's plan from fitting within Semester 8 and requires an extended schedule.
+ The v2 E2 rerun covers all eight professions; the minimum pairwise elective difference was seven courses across 28 profession pairs per transcript, exceeding the three-course target.

*Limitations:*

+ E1 and E3 are prior-run results, not refreshed v2 results. Advisor path validity and student usefulness still require human studies using the prepared instruments.
+ Provenance checks verify non-empty paths and source labels, not the underlying source documents or advisor approval. Some labels and review statuses are runtime defaults.
+ The 30 job postings are synthetic (`NOT ACTUAL`) and cover only Data Scientist, Cybersecurity Analyst, and Web Developer.
+ Docker bundles native SWI-Prolog, but workstations without `swipl` use the Python fallback. The recorded case-study run also used the in-memory graph fallback, not live Neo4j/GDS.
+ Current data cover ITS Informatics only; there is no class-hour conflict resolution or cross-department MBKM support.

*Possible improvements:*

+ Add multi-program/enrichment courses catalogs through a `program_id` namespace and an administrator CSV upload interface.
+ Add GPA/IPK trajectory forecasting alongside credit-cap rules.
+ Support client-side SIAKAD transcript import without persistent PII.
+ Acquire employer-verified Indonesian job-posting evidence for all target professions.
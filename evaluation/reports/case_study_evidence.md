# Study Path Planner — Live Input → Processing → Output Case Study Evidence

> **Generated:** 2026-12-14 15:15 UTC
> **Engine Mode:** `REASONING_MODE=live` (`HybridReasoningEngine`: SymPy CNF + Prolog FOL + Z3 MaxSMT & Unsat Core)

## Case Study 1 — Rani (Semester 3 · Target: Data Scientist · Failed `EF234103 Aljabar Linear`)

### 1. Input
- **Current semester:** `3` | **Target:** `Data Scientist (PROF_DS)` | **Max SKS:** `24` | **Term parity:** `Ganjil/Genap enforced`
- **Transcript:** `9` courses — passed 8 courses (`EF234101 A`, `KM234101 AB`, `KM234201 B`, `EF234201 A`, `EF234305 AB`, `EF234402 A`, `EF234404 AB`, `EF234306 B`) and **failed `EF234103 Aljabar Linear (E)`**.

### 2. Symbolic Processing Trace
- **Provider:** `HybridReasoningEngine (Prolog=python-fol-fallback, SymPy CNF, z3_maxsmt_unsat_core, Graph=in-memory-dag)`
- **Solve time:** `322.44 ms`
- **Prolog `has_skill` (Holds):** Python Programming, Probability & Statistics, Data Structures & Algorithms, SQL & Database Design
- **Prolog `gap` (Missing):** Machine Learning, Linear Algebra, Data Mining & Analytics, Deep Learning, Big Data Processing
- **Prolog `blocked` (Downstream of `EF234103`):** EF234204 Komputasi Numerik, EF234406 Pembelajaran Mesin, EF234510 Pengolahan Citra dan Visi Komputer, EF234511 Ilmu Data, EF234611 Deep Learning, EF234612 Komputasi Evolusioner dan Jaringan Syaraf
- **Sample SymPy CNF Clauses:** `CNF(EF234202): EF234102 ; CNF(EF234203): EF234102 ; CNF(EF234204): EF234103 ; CNF(EF234301): EF234101`
- **Z3 Genuine `unsat_core()` within Sem 8:** `prereq_EF234202_0, prereq_EF234303_0, prereq_EF234502_0, req_core_EF234502, term_EF234303, term_EF234502`

### 3. Output Schedule & Key Explanations
- **Status:** `extended` | **Readiness:** `46.1% → 100.0%`

| Semester | Term | SKS | Key Courses Scheduled |
| :---: | :---: | :---: | :--- |
| Sem 4 | Genap | 11/24 | `EF234403` Otomata, `EF234405` Perancangan dan Analisis Algoritma, `EF234615` Kerja Praktik, `UG234904` Agama |
| Sem 5 | Ganjil | 24/24 | `EF234103` Aljabar Linear *(Retake)*, `EF234102` Sistem Digital, `EF234301` Pemrograman Web, `EF234302` Pemrograman Berorientasi Objek, `EF234503` Pemodelan dan Simulasi, `EF234708` Pra-Tugas Akhir, `UG234901` Pancasila, `UG234903` Bahasa Indonesia, `EF234706` Big Data *(Rec. Elective)* |
| Sem 6 | Genap | 22/24 | `EF234202` Sistem Operasi, `EF234203` Organisasi Komputer, `EF234406` Pembelajaran Mesin, `EF234407` Perancangan Perangkat Lunak, `EF234602` Interaksi Manusia dan Komputer, `EF234801` Tugas Akhir |
| Sem 7 | Ganjil | 24/24 | `EF234303` Jaringan Komputer, `EF234304` Teori Graf, `EF234501` Pemrograman Berbasis Kerangka Kerja, `EF234504` Grafika Komputer, `EF234505` Rekayasa Sistem Berbasis Pengetahuan, `EF234508` Sistem Informasi, `UG234902` Kewarganegaraan, `EF234511` Ilmu Data *(Rec. Elective)* |
| Sem 8 | Genap | 9/24 | `EF234204` Komputasi Numerik, `EF234401` Pemrograman Jaringan, `EF234611` Deep Learning *(Rec. Elective)* |
| Sem 9 | Ganjil | 3/24 | `EF234502` Keamanan Informasi |

- **Explanation (`EF234406 Pembelajaran Mesin`):** Compulsory core course scheduled in Semester 6; also builds Machine Learning required for Data Scientist. Waits until Semester 6 because prerequisite EF234103 (Aljabar Linear), retaken in Semester 5 was previously failed.
- **Explanation (`EF234511 Ilmu Data`):** Recommended elective for Data Scientist (utility 0.71): teaches Data Mining & Analytics with direct ESCO & Indonesian job-posting provenance. Waits until Semester 7 because prerequisite EF234103 (Aljabar Linear), retaken in Semester 5 was previously failed.

---

## Case Study 2 — Dual-Grade Boundary (`C`/`BC` Weak Skills vs. `>= B` Mastery)

### 1. Input
- **Current semester:** `2` | **Transcript:** `EF234101 (C)`, `EF234201 (BC)`, `EF234103 (B)` | **Policy:** `pass_threshold = C`, `skill_threshold = B`

### 2. Processing & Output
- **Mastered skills (`has_skill`, >= B):** Linear Algebra
- **Weak/reviewable skills (`weak_skill`, C–BC):** Python Programming (C), Data Structures & Algorithms (BC)
- **No forced retake:** `EF234101` in schedule = `False`; `EF234201` in schedule = `False`
- **Downstream unlocked:** `EF234302 Pemrograman Berorientasi Objek` scheduled in `Semester 3` and `EF234306 Konsep Kecerdasan Artifisial` in `Semester 3`.

---

## Case Study 3 — What-If Failure Cascade (Budi · Cybersecurity Analyst · Simulated Fail `EF234303 Jaringan Komputer`)

### 1. Input
- **Baseline persona:** `Budi (Sem 4, PROF_CS)` — passed `EF234101`, `EF234102`, `EF234201`, `EF234202`, `EF234303`.
- **What-If event:** `EF234303 Jaringan Komputer` toggled to `fail`.

### 2. Processing & Output
- **Solve time:** `1406.92 ms` | **Blocked downstream courses:** `8`
- **Graduation impact:** `Baseline Sem 10 → Revised Sem 10 (+0 sem)`
- **Blocked causal chains (top 5):**
  - `EF234303 → EF234401` (Pemrograman Jaringan, depth 1)
  - `EF234303 → EF234502` (Keamanan Informasi, depth 1)
  - `EF234303 → EF234506` (Teknologi Antar Jaringan, depth 1)
  - `EF234303 → EF234507` (Jaringan Nirkabel, depth 1)
  - `EF234303 → EF234603` (Komputasi Bergerak, depth 1)

| Course | Baseline | Revised | Change |
| :--- | :---: | :---: | :---: |
| `EF234306` Konsep Kecerdasan Artifisial | Sem 5 | Sem 7 | `delayed` |
| `EF234502` Keamanan Informasi | Sem 5 | Sem 7 | `delayed` |
| `UG234901` Pancasila | Sem 5 | Sem 9 | `delayed` |
| `EF234404` Manajemen Basis Data | Sem 6 | Sem 8 | `delayed` |
| `EF234405` Perancangan dan Analisis Algoritma | Sem 6 | Sem 8 | `delayed` |
| `EF234406` Pembelajaran Mesin | Sem 6 | Sem 8 | `delayed` |
| `EF234304` Teori Graf | Sem 7 | Sem 9 | `delayed` |
| `EF234501` Pemrograman Berbasis Kerangka Kerja | Sem 7 | Sem 9 | `delayed` |
| `EF234504` Grafika Komputer | Sem 7 | Sem 9 | `delayed` |
| `EF234505` Rekayasa Sistem Berbasis Pengetahuan | Sem 7 | Sem 9 | `delayed` |

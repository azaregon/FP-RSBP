# Study Path Planner — Live Input → Processing → Output Case Study Evidence

> **Generated:** 2026-12-15 16:13 UTC
> **Engine Mode:** `REASONING_MODE=live` (`HybridReasoningEngine`: SymPy CNF + Prolog FOL + Z3 MaxSMT & Unsat Core)

## Case Study 1 — Rani (Semester 3 · Target: Data Scientist · Failed `EF234103 Aljabar Linier`)

### 1. Input
- **Current semester:** `3` | **Target:** `Data Scientist (PROF_DS)` | **Max SKS:** `24` | **Term parity:** `Ganjil/Genap enforced`
- **Transcript:** `10` courses — passed 9 courses (EF234101 Dasar Pemrograman (A), SM234101 Kalkulus 1 (AB), SM234201 Kalkulus 2 (B), EF234201 Struktur Data (A), EF234104 Sistem Basis Data (A), EF234305 Matematika Diskrit (AB), EF234402 Probabilitas dan Statistik (A), EF234404 Manajemen Basis Data (AB), EK234201 Konsep Kecerdasan Artifisial (B)) and **failed `EF234103 Aljabar Linier (E)`**.

### 2. Symbolic Processing Trace
- **Provider:** `HybridReasoningEngine (Prolog=python-fol-fallback, SymPy CNF, z3_maxsmt_unsat_core, Graph=in-memory-dag)`
- **Solve time:** `3186.26 ms`
- **Prolog `has_skill` (Holds):** Python (computer programming), Statistics, Algebra, Algorithms, Sql
- **Prolog `gap` (Missing):** Machine learning, Data mining, Deep learning, Analyse big data, Natural language processing, Cloud technologies, Computer vision
- **Prolog `blocked` (Downstream of `EF234103`):** EF234204 Komputasi Numerik
- **Sample SymPy CNF Clauses:** `CNF(EF234202): EF234102 ; CNF(EF234203): EF234102 ; CNF(EF234204): EF234103 ; CNF(EF234301): EF234104`
- **Z3 Genuine `unsat_core()` within Sem 8:** `prereq_EF234202_0, prereq_EF234303_0, prereq_EF234502_0, req_core_EF234502, term_EF234303, term_EF234502`

### 3. Output Schedule & Key Explanations
- **Status:** `extended` | **Readiness:** `45.7% → 64.4%`

| Semester | Term | SKS | Key Courses Scheduled |
| :---: | :---: | :---: | :--- |
| Sem 4 | Genap | 11/24 | `EF234405` Perancangan dan Analisis Algoritma, `EF234406` Pembelajaran Mesin, `EF234605` Proyek Puncak, `UG234915` Kewirausahaan Berbasis Teknologi |
| Sem 5 | Ganjil | 21/24 | `EF234103` Aljabar Linier *(Retake)*, `EF234102` Sistem Digital, `EF234301` Pemrograman Web, `EF234304` Teori Graf, `EF234307` Konsep Pengembangan Perangkat Lunak, `UG234911` Pancasila, `UG234912` Bahasa Indonesia, `EF234518` Penambangan Data *(Rec. Elective)* |
| Sem 6 | Genap | 14/24 | `EE234101` Pengantar Teknologi Elektro dan Informatika Cerdas, `EF234202` Sistem Operasi, `EF234603` Kerja Praktik, `UG234901` Agama Islam, `UG234913` Kewarganegaraan |
| Sem 7 | Ganjil | 24/24 | `EF234302` Pemrograman Berorientasi Objek, `EF234303` Jaringan Komputer, `EF234503` Pemodelan dan Simulasi, `EF234701` Etika Profesi, `EF234707` Pemrograman Data Sains Terapan *(Rec. Elective)*, `EF234519` Pengantar Sistem Cerdas (Pengayaan) *(Rec. Elective)*, `EF234710` Gim Cerdas *(Rec. Elective)*, `EF234726` Robotika *(Rec. Elective)* |
| Sem 8 | Genap | 20/24 | `EF234203` Organisasi Komputer, `EF234204` Komputasi Numerik, `EF234601` Pemrograman Perangkat Bergerak, `EF234602` Interaksi Manusia dan Komputer, `ER234301` Perancangan Perangkat Lunak, `UG234914` Bahasa Inggris, `EF234617` Sistem Informasi Geografis *(Rec. Elective)* |
| Sem 9 | Ganjil | 17/24 | `EF234501` Pemrograman Berbasis Kerangka Kerja, `EF234502` Keamanan Informasi, `EF234504` Grafika Komputer, `EF234505` Rekayasa Sistem Berbasis Pengetahuan, `EF234702` Proposal Tugas Akhir, `UG234916` Aplikasi Teknologi & Transformasi Digital |
| Sem 10 | Genap | 10/24 | `EF234401` Pemrograman Jaringan, `EF234403` Otomata, `EF234801` Tugas Akhir |

- **Explanation (`EF234406 Pembelajaran Mesin`):** Compulsory core course scheduled in Semester 4; also builds Machine learning required for Data Scientist.
- **Explanation (`EF234518 Penambangan Data`):** Recommended elective for Data Scientist (utility 0.71): teaches Data mining with direct ESCO & Indonesian job-posting provenance.

---

## Case Study 2 — Dual-Grade Boundary (`C`/`BC` Weak Skills vs. `>= B` Mastery)

### 1. Input
- **Current semester:** `2` | **Transcript:** `EF234101 (C)`, `EF234201 (BC)`, `EF234103 (B)` | **Policy:** `pass_threshold = C`, `skill_threshold = B`

### 2. Processing & Output
- **Mastered skills (`has_skill`, >= B):** Algebra
- **Weak/reviewable skills (`weak_skill`, C–BC):** Python (computer programming) (C), Algorithms (BC)
- **No forced retake:** `EF234101` in schedule = `False`; `EF234201` in schedule = `False`
- **Downstream unlocked:** `EF234302 Pemrograman Berorientasi Objek` scheduled in `Semester 5` and `EK234201 Konsep Kecerdasan Artifisial` in `Semester 9`.

---

## Case Study 3 — What-If Failure Cascade (Budi · Cybersecurity Analyst · Simulated Fail `EF234303 Jaringan Komputer`)

### 1. Input
- **Baseline persona:** `Budi (Sem 4, PROF_CS)` — passed `EF234101 Dasar Pemrograman`, `EF234203 Organisasi Komputer`, `EF234102 Sistem Digital`, `EF234201 Struktur Data`, `EF234202 Sistem Operasi`, `EF234303 Jaringan Komputer`.
- **What-If event:** `EF234303 Jaringan Komputer` toggled to `fail`.

### 2. Processing & Output
- **Solve time:** `18220.29 ms` | **Blocked downstream courses:** `8`
- **Graduation impact:** `Baseline Sem 12 → Revised Sem 12 (+0 sem)`
- **Blocked causal chains (top 5):**
  - `EF234303 → EF234401` (Pemrograman Jaringan, depth 1)
  - `EF234303 → EF234502` (Keamanan Informasi, depth 1)
  - `EF234303 → EF234506` (Teknologi Antar Jaringan, depth 1)
  - `EF234303 → EF234507` (Jaringan Nirkabel, depth 1)
  - `EF234303 → EF234604` (Komputasi Bergerak, depth 1)

| Course | Baseline | Revised | Change |
| :--- | :---: | :---: | :---: |
| `EF234104` Sistem Basis Data | Sem 5 | Sem 9 | `delayed` |
| `EF234302` Pemrograman Berorientasi Objek | Sem 5 | Sem 9 | `delayed` |
| `EF234502` Keamanan Informasi | Sem 5 | Sem 9 | `delayed` |
| `EF234404` Manajemen Basis Data | Sem 6 | Sem 10 | `delayed` |
| `EF234501` Pemrograman Berbasis Kerangka Kerja | Sem 7 | Sem 11 | `delayed` |
| `EF234504` Grafika Komputer | Sem 7 | Sem 11 | `delayed` |
| `UG234916` Aplikasi Teknologi & Transformasi Digital | Sem 7 | Sem 11 | `delayed` |
| `EF234514` Tata Kelola Teknologi Informasi | Sem 7 | Dropped | `dropped` |
| `EF234704` Komputasi Awan | Sem 7 | Dropped | `dropped` |
| `UG234914` Bahasa Inggris | Sem 8 | Sem 6 | `moved_earlier` |

# Study Path Planner — Live Input → Processing → Output Case Study Evidence

> **Generated:** 2026-12-15 15:05 UTC
> **Engine Mode:** `REASONING_MODE=live` (`HybridReasoningEngine`: SymPy CNF + Prolog FOL + Z3 MaxSMT & Unsat Core)

## Case Study 1 — Rani (Semester 3 · Target: Data Scientist · Failed `EF234103 Aljabar Linier`)

### 1. Input
- **Current semester:** `3` | **Target:** `Data Scientist (PROF_DS)` | **Max SKS:** `24` | **Term parity:** `Ganjil/Genap enforced`
- **Transcript:** `10` courses — passed 9 courses (EF234101 Dasar Pemrograman (A), SM234101 Kalkulus 1 (AB), SM234201 Kalkulus 2 (B), EF234201 Struktur Data (A), EF234104 Sistem Basis Data (A), EF234305 Matematika Diskrit (AB), EF234402 Probabilitas dan Statistik (A), EF234404 Manajemen Basis Data (AB), EK234201 Konsep Kecerdasan Artifisial (B)) and **failed `EF234103 Aljabar Linier (E)`**.

### 2. Symbolic Processing Trace
- **Provider:** `HybridReasoningEngine (Prolog=python-fol-fallback, SymPy CNF, z3_maxsmt_unsat_core, Graph=in-memory-dag)`
- **Solve time:** `1636.49 ms`
- **Prolog `has_skill` (Holds):** Python (computer programming), Statistics, Algebra, Algorithms, Sql
- **Prolog `gap` (Missing):** Machine learning, Data mining, Deep learning, Analyse big data, Natural language processing, Cloud technologies, Computer vision
- **Prolog `blocked` (Downstream of `EF234103`):** EF234713 Komputasi Kuantum
- **Sample SymPy CNF Clauses:** `CNF(EF234202): EF234203 ; CNF(EF234203): EF234102 ; CNF(EF234204): EF234102 ; CNF(EF234301): EF234104`
- **Z3 Genuine `unsat_core()` within Sem 8:** `prereq_EF234202_0, prereq_EF234203_0, prereq_EF234303_0, req_core_EF234303, term_EF234202, term_EF234203, term_EF234303`

### 3. Output Schedule & Key Explanations
- **Status:** `extended` | **Readiness:** `45.7% → 64.4%`

| Semester | Term | SKS | Key Courses Scheduled |
| :---: | :---: | :---: | :--- |
| Sem 4 | Genap | 5/24 | `EF234406` Pembelajaran Mesin, `UG234901` Agama Islam |
| Sem 5 | Ganjil | 3/24 | `EF234102` Sistem Digital |
| Sem 6 | Genap | 3/24 | `EF234203` Organisasi Komputer |
| Sem 7 | Ganjil | 22/24 | `EF234103` Aljabar Linier *(Retake)*, `EF234301` Pemrograman Web, `EF234302` Pemrograman Berorientasi Objek, `EF234501` Pemrograman Berbasis Kerangka Kerja, `UG234911` Pancasila, `UG234912` Bahasa Indonesia, `UG234916` Aplikasi Teknologi & Transformasi Digital, `EF234707` Pemrograman Data Sains Terapan *(Rec. Elective)* |
| Sem 8 | Genap | 24/24 | `EF234202` Sistem Operasi, `EF234401` Pemrograman Jaringan, `EF234605` Proyek Puncak, `EF234801` Tugas Akhir, `ER234301` Perancangan Perangkat Lunak, `UG234913` Kewarganegaraan, `UG234914` Bahasa Inggris, `UG234915` Kewirausahaan Berbasis Teknologi |
| Sem 9 | Ganjil | 13/24 | `EF234303` Jaringan Komputer, `EF234304` Teori Graf, `EF234710` Gim Cerdas *(Rec. Elective)*, `EF234726` Robotika *(Rec. Elective)* |
| Sem 10 | Genap | 23/24 | `EE234101` Pengantar Teknologi Elektro dan Informatika Cerdas, `EF234204` Komputasi Numerik, `EF234403` Otomata, `EF234405` Perancangan dan Analisis Algoritma, `EF234601` Pemrograman Perangkat Bergerak, `EF234602` Interaksi Manusia dan Komputer, `EF234603` Kerja Praktik, `EF234617` Sistem Informasi Geografis *(Rec. Elective)* |
| Sem 11 | Ganjil | 24/24 | `EF234307` Konsep Pengembangan Perangkat Lunak, `EF234502` Keamanan Informasi, `EF234503` Pemodelan dan Simulasi, `EF234504` Grafika Komputer, `EF234505` Rekayasa Sistem Berbasis Pengetahuan, `EF234701` Etika Profesi, `EF234702` Proposal Tugas Akhir, `EF234519` Pengantar Sistem Cerdas (Pengayaan) *(Rec. Elective)*, `EF234518` Penambangan Data *(Rec. Elective)* |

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
- **Downstream unlocked:** `EF234302 Pemrograman Berorientasi Objek` scheduled in `Semester 3` and `EK234201 Konsep Kecerdasan Artifisial` in `Semester 3`.

---

## Case Study 3 — What-If Failure Cascade (Budi · Cybersecurity Analyst · Simulated Fail `EF234303 Jaringan Komputer`)

### 1. Input
- **Baseline persona:** `Budi (Sem 4, PROF_CS)` — passed `EF234101 Dasar Pemrograman`, `EF234203 Organisasi Komputer`, `EF234102 Sistem Digital`, `EF234201 Struktur Data`, `EF234202 Sistem Operasi`, `EF234303 Jaringan Komputer`.
- **What-If event:** `EF234303 Jaringan Komputer` toggled to `fail`.

### 2. Processing & Output
- **Solve time:** `14975.88 ms` | **Blocked downstream courses:** `11`
- **Graduation impact:** `Baseline Sem 11 → Revised Sem 11 (+0 sem)`
- **Blocked causal chains (top 5):**
  - `EF234303 → EF234502` (Keamanan Informasi, depth 1)
  - `EF234303 → EF234506` (Teknologi Antar Jaringan, depth 1)
  - `EF234303 → EF234507` (Jaringan Nirkabel, depth 1)
  - `EF234303 → EF234508` (Sistem Terdistribusi, depth 1)
  - `EF234303 → EF234604` (Komputasi Bergerak, depth 1)

| Course | Baseline | Revised | Change |
| :--- | :---: | :---: | :---: |
| `SM234101` Kalkulus 1 | Sem 5 | Sem 7 | `delayed` |
| `EF234501` Pemrograman Berbasis Kerangka Kerja | Sem 5 | Sem 11 | `delayed` |
| `EF234704` Komputasi Awan | Sem 5 | Dropped | `dropped` |
| `EF234607` Keamanan Aplikasi | Sem 6 | Sem 8 | `delayed` |
| `SM234201` Kalkulus 2 | Sem 6 | Sem 8 | `delayed` |
| `UG234901` Agama Islam | Sem 6 | Sem 8 | `delayed` |
| `EF234606` Keamanan Jaringan | Sem 6 | Sem 10 | `delayed` |
| `EF234305` Matematika Diskrit | Sem 7 | Sem 9 | `delayed` |
| `UG234912` Bahasa Indonesia | Sem 7 | Sem 11 | `delayed` |
| `EF234404` Manajemen Basis Data | Sem 8 | Sem 6 | `moved_earlier` |

# Bab 1 — Audit dan Pembersihan Basis Data Kurikulum, ESCO v1.2.1, serta Lowongan Kerja

## 1.1 Sumber Kebenaran dan Penyelarasan `import/` serta `v2/import/`
Seluruh data kurikulum pada `import/` dan `v2/import/` kini diselaraskan dengan sumber resmi **Rekap MK Prodi S1 Teknik Informatika ITS Berdasar MK Prasyarat** (Excel kurikulum) serta **Module Handbook Bachelor of Informatics Program (BIP)**. Berkas Excel memiliki 104 baris mata kuliah; kode `UG234901-6` dipecah menjadi 6 mata kuliah agama sehingga total menjadi **109 mata kuliah unik** pada kedua dataset. `v2/import/*.csv` tetap menjadi *single source of truth* untuk artefak pengayaan v2 (OWL, SPARQL, dan 30 lowongan kerja sintetis).

Audit dan pembersihan yang dilakukan:
1. **Penyelarasan kode, nama, SKS, semester, dan tipe (`core`/`elective`)**:
   - Kode, nama, SKS (dari sheet `IN - SKS`), semester, dan klasifikasi `core`/`elective` (dideteksi dari sel kode Excel yang ber-*font bold*) mengikuti Excel: **49 `core`** dan **60 `elective`**.
   - Dua mata kuliah fiktif yang tidak terdapat pada Excel resmi dihapus.
   - Kode Kurikulum 2023 diselaraskan (`SM234101` *Kalkulus 1*, `SM234201` *Kalkulus 2*, `EK234201` *Konsep Kecerdasan Artifisial*, `ER234301` *Perancangan Perangkat Lunak*, `EF234603` *Kerja Praktik* 4 SKS, `EF234702` *Proposal Tugas Akhir* 2 SKS, `EF234801` *Tugas Akhir* 5 SKS, serta mata kuliah wajib universitas `UG2349xx`).
2. **Aturan Administratif Khusus**:
   - Kolom `min_semester` dan `min_credits` pada `courses.csv` dipertahankan pada kedua dataset: `EF234603` (*Kerja Praktik*) memiliki `min_semester = 4`, dan `EF234702` (*Proposal Tugas Akhir*) memiliki `min_credits = 120`.
3. **Prasyarat (`prerequisites.csv`)**:
   - Memuat **49 relasi prasyarat** resmi (`min_grade = D`, `logic_group = AND`): **48 relasi** langsung dari Peta Studi IF ITS (*Bara Peta Studi*) ditambah **1 relasi** `EF234702 Proposal Tugas Akhir -> EF234801 Tugas Akhir`.
   - Seluruh prasyarat tambahan/inferensi yang tidak ada pada Peta Studi (mis. untuk matkul pilihan tanpa prasyarat dan Topik Khusus) telah dibersihkan, serta relasi yang keliru (`EF234102 -> EF234202`, `EF234103 -> EF234204`, `EF234305 -> EF234402`, `EF234307 -> ER234301`, `EF234302 -> EF234501/504/601/602`, `EF234303 -> EF234401`, `SM234201 -> EF234403`) telah diperbaiki.
   - Seluruh graf prasyarat telah diverifikasi secara algoritmik (*Kahn's topological sort*) dengan hasil **0 siklus (DAG valid)**.
4. **Topik Penjurusan (`topics.csv` & `course_topics.csv`)**:
   - `topics.csv` memuat **9 topik**: 8 penjurusan resmi Excel + `GENERAL`:
     - `NETICS` — Teknologi Jaringan dan Keamanan Siber Cerdas (NETICS/AJK)
     - `NCC` — Komputasi Berbasis Jaringan (NCC/KBJ)
     - `AP` — Algoritma dan Pemrograman (AP)
     - `IIM` — Manajemen Cerdas Informasi (IIM/MCI)
     - `SE` — Rekayasa Perangkat Lunak (SE/RPL)
     - `ICV` — Komputasi Cerdas dan Visi (ICV/KCV)
     - `AMC` — Pemodelan dan Komputasi Terapan (AMC/PKT)
     - `GIGA` — Grafika, Interaksi, Gim, dan Analitik (GIGA)
     - `GENERAL` — General and Non-Lab
   - `course_topics.csv` memuat **109 relasi** (tepat satu topik per mata kuliah) sesuai emoji penjurusan pada sheet `IN` Excel; mata kuliah tanpa emoji dipetakan ke `GENERAL`.
5. **Transkrip Mahasiswa (`transcripts.csv`)**:
   - Memuat **22 baris** transkrip Rani, Budi, dan Sari pada kedua dataset. Kode mata kuliah diselaraskan ke kode resmi Kurikulum 2023 (`SM234101`, `SM234201`, `EK234201`).
   - Ditambahkan riwayat akademik agar konsisten dengan prasyarat baru: `STU_RANI` menambah `EF234104` (A), `STU_BUDI` menambah `EF234203` (B), dan `STU_SARI` menambah `EF234104` (AB).
   - Skala nilai lulus mengikuti pedoman ITS: `A, AB, B, BC, C, D` (lulus) dan `E` (gagal).

---

## 1.2 Pemetaan Skill ESCO v1.2.1 (`skills.csv`, `teaches_skill.csv`, `required_for.csv`)
Seluruh **38 skill** pada `skills.csv` telah dipetakan ke **URI UUID resmi ESCO v1.2.1** (`http://data.europa.eu/esco/skill/<uuid>`) tanpa placeholder. Setiap skill memiliki:
- `name` (*snake_case* untuk kompatibilitas backward)
- `pref_label` (*preferredLabel* berbahasa Inggris dari ESCO v1.2.1)
- `alt_labels` (*alternativeLabel* dari ESCO v1.2.1)
- `esco_uri` (URI `http://data.europa.eu/esco/skill/<uuid>`)
- `topic_id` valid (relasi `PART_OF` ke salah satu dari 9 topik)

Seluruh **109 mata kuliah** memiliki minimal 1 skill pada `teaches_skill.csv` (**121 relasi**) dan tepat 1 topik pada `course_topics.csv` (**109 relasi**). Dataset akar dan `v2/import/required_for.csv` masing-masing memuat **78 relasi** untuk **8 profesi** (`PROF_DS`, `PROF_CS`, `PROF_WD`, `PROF_AI`, `PROF_NC`, `PROF_ME`, `PROF_IT`, `PROF_SM`). Pada v2, 30 lowongan sintetis tetap hanya mencakup tiga profesi (`PROF_DS`, `PROF_CS`, `PROF_WD`); cakupan lowongan ini berbeda dari cakupan pemetaan skill-profesi.

---

## 1.3 Pemodelan 30 Lowongan Kerja Sintetis `(NOT ACTUAL)`
Untuk melengkapi knowledge base v2 (10 lowongan per profesi untuk 3 profesi: `PROF_DS`, `PROF_CS`, `PROF_WD`), dibuat **30 node `:JobPosting`** pada:
- `v2/import/job_postings.csv` (seluruh `title`, `company`, dan `source_url` ditandai `(NOT ACTUAL)` serta atribut `is_actual = false`),
- `v2/import/job_requires_skill.csv` (180 relasi `REQUIRES_SKILL` dengan bobot `weight`),
- `v2/import/job_for_profession.csv` (30 relasi `FOR_PROFESSION`).

Lowongan kerja ini bersifat pelengkap knowledge base (tidak mengubah logika rekomendasi utama pada Q3/Q4, namun dapat dianalisis melalui Q6).

---

## 1.4 Evaluasi dan Regenerasi Skrip Cypher Dataset Akar (`cypher/`)
Skrip Cypher dataset akar telah diregenerasi dari `import/*.csv` agar sinkron dengan data final:
1. `cypher/00_standalone_seed.cypher` dan `cypher/00_standalone_seed_commented.cypher` kini memuat 109 mata kuliah, 49 prasyarat, 38 skill ESCO v1.2.1, 9 topik, 8 profesi, 121 relasi `TEACHES_SKILL`, dan 22 transkrip; seluruh kode dan topik lama sudah tidak digunakan lagi.
2. `cypher/01_schema_and_import.cypher` diperbarui untuk memuat kolom `min_semester`/`min_credits` serta `pref_label`/`alt_labels`; `cypher/02_core_queries_and_validation.cypher` menggunakan topik default `ICV`.
3. `cypher/03_prerequisites_commented.cypher` memuat 49 relasi prasyarat sesuai Peta Studi final.
4. `cypher/04_covers_ef234602_604.cypher` (5 baris) berisi patch pemetaan topik `GIGA`/`GENERAL`/`NCC`, sementara pada `v2/` seluruh relasi `COVERS` sudah tercakup otomatis melalui `v2/import/course_topics.csv` pada `LOAD CSV` di `v2/cypher/01_schema_and_import.cypher`.
5. Perbedaan dataset akar dan v2: kedua dataset memuat 8 profesi dan 78 relasi `REQUIRED_FOR`; v2 menambahkan 30 `:JobPosting` untuk tiga profesi, beserta 180 `REQUIRES_SKILL` dan 30 `FOR_PROFESSION`.

# Bab 1 — Audit dan Pembersihan Basis Data Kurikulum, ESCO v1.2.1, serta Lowongan Kerja

## 1.1 Sumber Kebenaran dan Perubahan pada `v2/import/`
Seluruh berkas sumber asli pada direktori akar (`import/` dan `cypher/`) dipertahankan tanpa modifikasi. Seluruh pembaruan ditempatkan pada `v2/` dengan `v2/import/*.csv` sebagai *single source of truth*.

Audit terhadap **Daftar Prasyarat Mata Kuliah (SIAKAD ITS Kurikulum 2023)**, **Data Kurikulum Program Studi (SIAKAD ITS 2023)**, dan **Module Handbook Bachelor of Informatics Program (BIP)** menghasilkan perbaikan berikut pada `v2/import/courses.csv` (total **111 mata kuliah**):
1. **Penyelarasan kode, SKS, semester, dan tipe (`core`/`elective`)**:
   - Menambahkan mata kuliah yang sebelumnya hilang namun menjadi prasyarat resmi pada SIAKAD, yaitu `EF234104` *Sistem Basis Data* (4 SKS, Sem 1) dan `EF234307` *Konsep Pengembangan Perangkat Lunak* (2 SKS, Sem 3), serta `EE234101` *Pengantar Teknologi Elektro dan Informatika Cerdas* (2 SKS, Sem 2).
   - Menyelaraskan kode mata kuliah Kurikulum 2023 (`SM234101` *Kalkulus 1*, `SM234201` *Kalkulus 2*, `EK234201` *Konsep Kecerdasan Artifisial*, `ER234301` *Perancangan Perangkat Lunak*, `EF234603` *Kerja Praktik* 4 SKS, `EF234702` *Proposal Tugas Akhir* 2 SKS, `EF234801` *Tugas Akhir* 5 SKS, serta penempatan mata kuliah wajib universitas `UG2349xx` pada Semester 6 dan 7).
   - Memperbaiki typo nama mata kuliah (misalnya *Sistem Terdistribusi*, *Pemrograman Pengolahan Sinyal*).
2. **Aturan Administratif Khusus**:
   - Menambahkan kolom `min_semester` dan `min_credits` pada `courses.csv`: `EF234603` (*Kerja Praktik*) memiliki `min_semester = 4`, dan `EF234702` (*Proposal Tugas Akhir*) memiliki `min_credits = 120`.
3. **Prasyarat (`prerequisites.csv`)**:
   - Memuat **53 relasi prasyarat** resmi dari SIAKAD + *Module Handbook* (`min_grade = D`, `logic_group = AND`).
   - Seluruh graf prasyarat telah diverifikasi secara algoritmik (*Kahn's topological sort*) dengan hasil **0 siklus (DAG valid)**.
4. **Topik Lab dan Topik General (`topics.csv` & `course_topics.csv`)**:
   - Delapan topik laboratorium asli (`SOFT`, `NETSEC`, `AI`, `ARCH`, `GAME`, `ALGO`, `DATA`, `MATH`) **tidak diubah sama sekali**.
   - Ditambahkan 1 topik `GENERAL` (*General and Non-Lab*) khusus untuk mata kuliah di luar laboratorium (`UG2349xx`, `EE234101`, `EF234603` Kerja Praktik, `EF234605` Capstone Project, `EF234701` Etika Profesi, `EF234702` Proposal Tugas Akhir, `EF234722` Magang, `EF234801` Tugas Akhir).
5. **Transkrip Mahasiswa (`transcripts.csv`)**:
   - Kode mata kuliah pada transkrip Rani, Budi, dan Sari diselaraskan ke kode resmi Kurikulum 2023 (`SM234101`, `SM234201`, `EK234201`). Pengambilan mata kuliah semester atas oleh Rani tetap dipertahankan sesuai aturan akademik ITS.
   - Skala nilai lulus mengikuti pedoman ITS: `A, AB, B, BC, C, D` (lulus) dan `E` (gagal).

---

## 1.2 Pemetaan Skill ESCO v1.2.1 (`skills.csv`, `teaches_skill.csv`, `required_for.csv`)
Seluruh **38 skill** pada `v2/import/skills.csv` telah dipetakan ke **URI UUID resmi ESCO v1.2.1** melalui ESCO REST API (`selectedVersion=v1.2.1`) tanpa placeholder. Setiap skill memiliki:
- `name` (*snake_case* untuk kompatibilitas backward)
- `pref_label` (*preferredLabel* berbahasa Inggris dari ESCO v1.2.1)
- `alt_labels` (*alternativeLabel* dari ESCO v1.2.1)
- `esco_uri` (URI `http://data.europa.eu/esco/skill/<uuid>`)
- `topic_id` (relasi `PART_OF` ke salah satu dari 9 topik)

Seluruh **111 mata kuliah** kini memiliki minimal 1 skill pada `teaches_skill.csv` (123 relasi), sementara `SK10` (*principles of artificial intelligence* / *knowledge_representation*) dipertahankan sesuai arahan.

---

## 1.3 Pemodelan 30 Lowongan Kerja Sintetis `(NOT ACTUAL)`
Untuk melengkapi knowledge base sesuai permintaan (10 lowongan per profesi untuk 3 profesi: `PROF_DS`, `PROF_CS`, `PROF_WD`), dibuat **30 node `:JobPosting`** pada:
- `v2/import/job_postings.csv` (seluruh `title`, `company`, dan `source_url` ditandai `(NOT ACTUAL)` serta atribut `is_actual = false`),
- `v2/import/job_requires_skill.csv` (180 relasi `REQUIRES_SKILL` dengan bobot `weight`),
- `v2/import/job_for_profession.csv` (30 relasi `FOR_PROFESSION`).

Lowongan kerja ini bersifat pelengkap knowledge base (tidak mengubah logika rekomendasi utama pada Q3/Q4, namun dapat dianalisis melalui Q6).

---

## 1.4 Evaluasi terhadap Skrip Cypher Lama (`cypher/00_*`, `03_*`, `04_*`)
Skrip pada folder `cypher/` lama dibiarkan utuh sesuai instruksi. Namun, apabila ingin dievaluasi atau diperbarui nantinya, berikut alasan mengapa skrip lama tidak lagi sinkron dengan data `v2/`:
1. `cypher/00_standalone_seed.cypher` & `00_standalone_seed_commented.cypher` masih menggunakan 61 mata kuliah lama dengan kode `KM234101`, `EF234306`, `EF234407`, serta tidak memuat `EF234104`, `EF234307`, `GENERAL`, `pref_label`/`alt_labels` ESCO v1.2.1, maupun 30 node `:JobPosting`.
2. `cypher/03_prerequisites_commented.cypher` masih mengacu pada kode lama dan tidak menyertakan prasyarat `EF234104 -> EF234301` dan `EF234307 -> ER234301` sesuai SIAKAD 2023.
3. `cypher/04_covers_ef234602_604.cypher` sudah tercakup secara otomatis oleh `v2/import/course_topics.csv` melalui `LOAD CSV` di `v2/cypher/01_schema_and_import.cypher` sehingga tidak diperlukan lagi sebagai patch terpisah di `v2/`.

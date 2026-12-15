# Bab 3 — Implementasi Knowledge Base Neo4j 2026.10.1 dan Artefak Dump

## 3.1 Model Graf Properti di Neo4j
Knowledge base pada Neo4j `2026.10.1` memodelkan entitas kurikulum dan data transaksional/pasar kerja secara terpadu:
- **Node**: `:Course` (109), `:Topic` (9), `:Skill` (38), `:Profession` (3), `:Student` (3), `:JobPosting` (30, seluruhnya bertanda `is_actual = false` dan `(NOT ACTUAL)`).
- **Relasi**:
  - `(:Course)-[:PREREQUISITE_OF {min_grade, logic_group}]->(:Course)` (49 relasi, bebas siklus)
  - `(:Course)-[:COVERS]->(:Topic)` (109 relasi)
  - `(:Course)-[:TEACHES_SKILL]->(:Skill)` (121 relasi)
  - `(:Skill)-[:PART_OF]->(:Topic)` (38 relasi)
  - `(:Skill)-[:REQUIRED_FOR {importance, weight}]->(:Profession)` (32 relasi)
  - `(:Student)-[:PASSED {grade}]->(:Course)` dan `[:FAILED {grade}]->(:Course)` (22 relasi)
  - `(:JobPosting)-[:REQUIRES_SKILL {weight}]->(:Skill)` (180 relasi) dan `[:FOR_PROFESSION]->(:Profession)` (30 relasi)

---

## 3.2 Skrip Impor dan Kueri Inti (`v2/cypher/`)
1. `v2/cypher/01_schema_and_import.cypher`: Membuat 6 *uniqueness constraint*, indeks nama profesi, dan mengimpor seluruh 13 berkas CSV dari `v2/import/`.
2. `v2/cypher/02_core_queries_and_validation.cypher`:
   - **GATE CHECK 1**: Memastikan 0 siklus pada relasi `PREREQUISITE_OF*1..`.
   - **Q1 & Q2**: Penutupan prasyarat profesi (*prerequisite closure*) dan semester paling awal tiap mata kuliah.
   - **Q3 & Q4**: Analisis *skill gap* dan rekomendasi mata kuliah yang dapat dijelaskan (*explainable*), menggunakan standar kelulusan ITS (`A, AB, B, BC, C, D`).
   - **Q5**: Simulasi dampak kegagalan (*what-if delay*).
   - **Q6**: Analitik permintaan skill dari 30 `:JobPosting` per profesi (pelengkap knowledge base).
   - **Q7**: Pemeriksaan syarat administratif `min_semester >= 4` (*Kerja Praktik*) dan `min_credits >= 120` (*Proposal Tugas Akhir*).
3. `v2/cypher/00_standalone_seed.cypher`: Skrip seed mandiri (827 baris) yang di-generate langsung dari `v2/import/*.csv` sebagai alternatif impor tanpa akses folder `import/` sekaligus sebagai cadangan *Cypher dump*.

---

## 3.3 Prosedur Pembuatan Neo4j Dump (`.dump`)
Karena instance Neo4j `2026.10.1` berjalan di lingkungan pengguna, langkah pembuatan berkas `.dump` dilakukan setelah impor berhasil:
1. Pastikan `GATE CHECK 1` mengembalikan 0 baris.
2. Matikan DBMS Neo4j `2026.10.1`, lalu jalankan:
   ```powershell
   neo4j-admin database dump neo4j --to-path=.\v2\dump\
   ```
3. Apabila `neo4j-admin` mengalami kendala versi atau hak akses, gunakan `v2/cypher/00_standalone_seed.cypher` sebagai artefak pemulihan (*logical Cypher dump*) yang merekonstruksi seluruh graf secara identik.

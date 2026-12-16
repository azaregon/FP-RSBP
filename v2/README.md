# Study Path Planner Knowledge Base (v2 — Latest, ITS Informatika 2023/2026)

Direktori `v2/` adalah artefak Knowledge Base **latest/terbaru yang telah dikoreksi dan divalidasi**. Direktori root `import/` tetap dipertahankan sebagai snapshot lama untuk kompatibilitas. Artefak `v2/` telah diselaraskan dengan:
1. **Kurikulum Program Studi S1 Teknik Informatika ITS (Tahun Kurikulum 2023)** berdasarkan *Daftar Prasyarat Mata Kuliah SIAKAD*, *Data Kurikulum Program Studi SIAKAD*, dan *Module Handbook Bachelor of Informatics Program (BIP)*.
2. **Taksonomi Skill ESCO v1.2.1** dengan URI UUID resmi dari portal/API ESCO (`http://data.europa.eu/esco/skill/...`), dilengkapi `pref_label` dan `alt_labels`.
3. **30 Lowongan Kerja Sintetis `(NOT ACTUAL)`** (10 per profesi: *Data Scientist*, *Cybersecurity Analyst*, *Web Developer*) sebagai pelengkap knowledge base.
4. **Ontologi OWL 2** (`study_path.owl` & `study_path.ttl`) yang siap dibuka di Protégé serta telah lolos 7 pemeriksaan konsistensi SPARQL (`0 pelanggaran`).

Dataset canonical ini mencakup 109 mata kuliah, 38 skill ESCO, 9 topik, dan 8 profesi. Metadata ringkas tersedia di `dataset_manifest.json`.

---

## Struktur Folder `v2/`

```text
v2/
├── README.md
├── import/                  # Single source of truth (CSV bersih & tervalidasi)
├── cypher/                  # Skrip Neo4j 2026.10.1 (schema/import, query, standalone seed)
├── ontology/                # Ontologi OWL 2 (.owl RDF/XML & .ttl Turtle)
├── sparql/                  # Kueri konsistensi SPARQL (a-g)
├── validation/              # Hasil eksekusi validasi SPARQL (.md & .csv)
├── scripts/                 # Skrip Python otomasi (validasi, ESCO, OWL, SPARQL)
└── docs/                    # Bab dokumentasi Laporan FP (Bahasa Indonesia)
```

---

## Cara Verifikasi Lokal (Python `venv`)

```powershell
# 0. Siapkan environment dan dependency untuk generator OWL/validator SPARQL
python -m venv v2\.venv
.\v2\.venv\Scripts\python.exe -m pip install -r v2\requirements.txt

# 1. Validasi integritas seluruh CSV & bebas siklus prasyarat (DAG)
.\v2\.venv\Scripts\python.exe v2\scripts\validate_csvs.py

# 2. Bangun ulang ontologi OWL (.owl & .ttl) dari CSV
.\v2\.venv\Scripts\python.exe v2\scripts\build_ontology.py

# 3. Jalankan 7 pemeriksaan konsistensi SPARQL
.\v2\.venv\Scripts\python.exe v2\scripts\run_sparql_checks.py
```

---

## Cara Import ke Neo4j 2026.10.1 & Membuat `.dump`

### Opsi A — Import via `LOAD CSV` (Disarankan)
1. Salin seluruh file `*.csv` di `v2/import/` ke folder `import/` milik instance Neo4j 2026.10.1 Anda.
2. Jalankan `v2/cypher/01_schema_and_import.cypher` di Neo4j Browser / `cypher-shell`.
3. Jalankan `v2/cypher/02_core_queries_and_validation.cypher` untuk memverifikasi `GATE CHECK 1` (0 siklus) dan kueri `Q1`–`Q7`.

### Opsi B — Standalone Seed (Tanpa folder `import/`)
1. Buka Neo4j Browser atau jalankan `cypher-shell` pada database kosong.
2. Eksekusi `v2/cypher/00_standalone_seed.cypher` (827 baris, dihasilkan otomatis dari `v2/import/*.csv`).

### Membuat File `.dump` (Neo4j 2026.10.1)
Hentikan database target terlebih dahulu, lalu jalankan:
```powershell
neo4j stop
neo4j-admin database dump neo4j --to-path=.\v2\dump\
neo4j start
```
Jika `neo4j-admin database dump` gagal karena perbedaan izin/konfigurasi, `v2/cypher/00_standalone_seed.cypher` berfungsi sebagai *Cypher-level dump* yang sepenuhnya deterministik.

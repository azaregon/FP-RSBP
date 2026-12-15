# Bab 2 — Perancangan Ontologi OWL 2 dan Validasi Konsistensi SPARQL

## 2.1 Alasan Menggabungkan TBox dan ABox dalam Satu Berkas Ontologi
Ontologi `v2/ontology/study_path.owl` (RDF/XML untuk Protégé) dan `v2/ontology/study_path.ttl` (Turtle) menggabungkan **TBox** (*Terminological Box*: kelas, properti, domain/range, disjointness, dan restriksi OWL) serta **ABox** (*Assertional Box*: 159 individu konkret dari Kurikulum ITS 2023, ESCO v1.2.1, Topik, dan Profesi) dalam satu berkas. Alasan arsitekturalnya:
1. **Validasi End-to-End dalam Satu Siklus**: Reasoner OWL maupun kueri SPARQL dapat langsung memeriksa apakah data faktual (ABox) mematuhi seluruh batasan skema (TBox) tanpa perlu proses *merge* manual di Protégé.
2. **Pemisahan Jelas antara Pengetahuan Kurikulum Statis dan Data Transaksional**: Sesuai batasan desain, entitas transaksional/input-output (`Student`, `Transcript`, `JobPosting`) **tidak dimasukkan** ke dalam ontologi OWL dan tetap dikelola di Neo4j. Dengan demikian, ABox OWL tetap ringkas, stabil, dan merepresentasikan pengetahuan domain yang bersifat kurikuler-okupasional.
3. **Kemudahan Pemeriksaan di Protégé**: Dosen/penguji cukup membuka satu berkas `study_path.owl` di Protégé untuk melihat struktur kelas sekaligus contoh individu dan relasi inferensinya.

---

## 2.2 Spesifikasi TBox Ontologi
- **Base IRI**: `https://informatika.its.ac.id/ontology/study-path#`
- **Kelas (CamelCase)**:
  - `Course` dengan subkelas `CoreCourse` dan `Elective` (`CoreCourse owl:disjointWith Elective`).
  - `Skill`, `Topic`, `Profession` (keempat kelas utama bersifat *pairwise disjoint*).
- **Object Properties (camelCase)**:
  - `prerequisiteOf` (`Course -> Course`, `owl:TransitiveProperty`) dengan invers `hasPrerequisite` (`owl:inverseOf :prerequisiteOf`).
  - `covers` (`Course -> Topic`), `teachesSkill` (`Course -> Skill`), `partOf` (`Skill -> Topic`), `requiredFor` (`Skill -> Profession`), `subTopicOf` (`Topic -> Topic`, `owl:TransitiveProperty`).
- **Aksioma Restriksi Kelas**:
  - `Course rdfs:subClassOf (covers some Topic)` dan `(teachesSkill some Skill)`.
  - `Skill rdfs:subClassOf (partOf exactly 1 Topic)`.
- **Statistik ABox**: **1.644 triple RDF**, **159 individu** (109 `Course` yang terdiri dari 49 `CoreCourse` dan 60 `Elective`, 38 `Skill`, 9 `Topic`, 3 `Profession`).

---

## 2.3 Hasil Pemeriksaan Konsistensi SPARQL (0 Pelanggaran)
Seluruh 7 kueri pada `v2/sparql/consistency_checks.rq` dijalankan menggunakan `rdflib` (Python in-memory) melalui `v2/scripts/run_sparql_checks.py`. Hasil lengkap tersimpan di `v2/validation/sparql_consistency_report.md` dan `v2/validation/sparql_results.csv`:

| Check ID | Deskripsi Pemeriksaan | Pelanggaran | Status |
|---|---|---:|---|
| `CHECK_A` | Semua `owl:Class` memiliki `rdfs:label` | 0 | PASS |
| `CHECK_B` | Seluruh relasi `ObjectProperty` memenuhi `rdfs:domain` & `rdfs:range` | 0 | PASS |
| `CHECK_C` | Tidak ada individu pada dua kelas yang `owl:disjointWith` | 0 | PASS |
| `CHECK_D` | Setiap `Course` memiliki tepat 1 tipe konkret (`CoreCourse` XOR `Elective`) | 0 | PASS |
| `CHECK_E` | Setiap `Skill` memiliki `Topic` (`partOf`) dan `escoUri` | 0 | PASS |
| `CHECK_F` | Tidak ada siklus prasyarat pada ABox (`prerequisiteOf+`) | 0 | PASS |
| `CHECK_G` | Setiap `Course` mengajarkan >= 1 `Skill` dan mencakup >= 1 `Topic` | 0 | PASS |

**Total Pelanggaran: 0**.

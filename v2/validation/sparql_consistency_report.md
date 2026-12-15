# Laporan Validasi Konsistensi SPARQL (v2)

- **Total Triples RDF**: 1644
- **CoreCourse**: 49, **Elective**: 60, **Skill**: 38, **Topic**: 9, **Profession**: 3

| Check ID | Deskripsi Pemeriksaan | Jumlah Pelanggaran | Status |
|---|---|---:|---|
| `CHECK_A` | Semua owl:Class memiliki rdfs:label | 0 | PASS (0 pelanggaran) |
| `CHECK_B` | Semua relasi ObjectProperty memenuhi rdfs:domain dan rdfs:range | 0 | PASS (0 pelanggaran) |
| `CHECK_C` | Tidak ada individu pada dua kelas yang owl:disjointWith | 0 | PASS (0 pelanggaran) |
| `CHECK_D` | Setiap Course memiliki tepat satu tipe konkret (CoreCourse XOR Elective) | 0 | PASS (0 pelanggaran) |
| `CHECK_E` | Setiap Skill memiliki tepat >=1 Topic (partOf) dan escoUri | 0 | PASS (0 pelanggaran) |
| `CHECK_F` | Tidak ada siklus prasyarat pada ABox (prerequisiteOf+) | 0 | PASS (0 pelanggaran) |
| `CHECK_G` | Setiap Course mengajarkan >=1 Skill dan mencakup >=1 Topic | 0 | PASS (0 pelanggaran) |

## Ringkasan Akhir

**Total Pelanggaran: 0** — Seluruh 7 pemeriksaan konsistensi SPARQL lulus tanpa pelanggaran (0 pelanggaran).

import csv
from rdflib import Graph

g = Graph()
g.parse("v2/ontology/study_path.ttl", format="turtle")

CHECKS = [
    ("CHECK_A", "Semua owl:Class memiliki rdfs:label", """
        PREFIX owl: <http://www.w3.org/2002/07/owl#>
        PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
        SELECT ?cls WHERE {
          ?cls a owl:Class .
          FILTER(!isBlank(?cls))
          FILTER NOT EXISTS { ?cls rdfs:label ?lbl }
        }
    """),
    ("CHECK_B", "Semua relasi ObjectProperty memenuhi rdfs:domain dan rdfs:range", """
        PREFIX owl: <http://www.w3.org/2002/07/owl#>
        PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
        SELECT ?s ?p ?o ?issue WHERE {
          ?p a owl:ObjectProperty ;
             rdfs:domain ?dom ;
             rdfs:range ?rng .
          ?s ?p ?o .
          OPTIONAL { ?s a/rdfs:subClassOf* ?sCls . FILTER(?sCls = ?dom) }
          OPTIONAL { ?o a/rdfs:subClassOf* ?oCls . FILTER(?oCls = ?rng) }
          BIND(IF(!BOUND(?sCls), "DOMAIN_VIOLATION", IF(!BOUND(?oCls), "RANGE_VIOLATION", "OK")) AS ?issue)
          FILTER(?issue != "OK")
        }
    """),
    ("CHECK_C", "Tidak ada individu pada dua kelas yang owl:disjointWith", """
        PREFIX owl: <http://www.w3.org/2002/07/owl#>
        PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
        SELECT ?ind ?c1 ?c2 WHERE {
          ?c1 owl:disjointWith ?c2 .
          ?ind a/rdfs:subClassOf* ?c1 .
          ?ind a/rdfs:subClassOf* ?c2 .
        }
    """),
    ("CHECK_D", "Setiap Course memiliki tepat satu tipe konkret (CoreCourse XOR Elective)", """
        PREFIX sp: <https://informatika.its.ac.id/ontology/study-path#>
        PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
        SELECT ?course (COUNT(DISTINCT ?concrete) AS ?typeCount) WHERE {
          ?course a/rdfs:subClassOf* sp:Course .
          OPTIONAL {
            ?course a ?concrete .
            FILTER(?concrete IN (sp:CoreCourse, sp:Elective))
          }
        }
        GROUP BY ?course
        HAVING (COUNT(DISTINCT ?concrete) != 1)
    """),
    ("CHECK_E", "Setiap Skill memiliki tepat >=1 Topic (partOf) dan escoUri", """
        PREFIX sp: <https://informatika.its.ac.id/ontology/study-path#>
        SELECT ?skill WHERE {
          ?skill a sp:Skill .
          FILTER(!EXISTS { ?skill sp:partOf ?t . ?t a sp:Topic } || !EXISTS { ?skill sp:escoUri ?uri })
        }
    """),
    ("CHECK_F", "Tidak ada siklus prasyarat pada ABox (prerequisiteOf+)", """
        PREFIX sp: <https://informatika.its.ac.id/ontology/study-path#>
        SELECT ?course WHERE {
          ?course sp:prerequisiteOf+ ?course .
        }
    """),
    ("CHECK_G", "Setiap Course mengajarkan >=1 Skill dan mencakup >=1 Topic", """
        PREFIX sp: <https://informatika.its.ac.id/ontology/study-path#>
        PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
        SELECT ?course WHERE {
          ?course a/rdfs:subClassOf* sp:Course .
          FILTER(!EXISTS { ?course sp:teachesSkill ?sk } || !EXISTS { ?course sp:covers ?tp })
        }
    """),
]

# Also run summary statistics query
STATS_Q = """
PREFIX sp: <https://informatika.its.ac.id/ontology/study-path#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT
  (COUNT(DISTINCT ?core) AS ?coreCourses)
  (COUNT(DISTINCT ?elec) AS ?electiveCourses)
  (COUNT(DISTINCT ?sk) AS ?skills)
  (COUNT(DISTINCT ?tp) AS ?topics)
  (COUNT(DISTINCT ?pr) AS ?professions)
WHERE {
  { ?core a sp:CoreCourse } UNION
  { ?elec a sp:Elective } UNION
  { ?sk a sp:Skill } UNION
  { ?tp a sp:Topic } UNION
  { ?pr a sp:Profession }
}
"""

stats = list(g.query(STATS_Q))[0]
total_violations = 0
rows_csv = []
md_lines = [
    "# Laporan Validasi Konsistensi SPARQL (v2)",
    "",
    f"- **Total Triples RDF**: {len(g)}",
    f"- **CoreCourse**: {stats.coreCourses}, **Elective**: {stats.electiveCourses}, "
    f"**Skill**: {stats.skills}, **Topic**: {stats.topics}, **Profession**: {stats.professions}",
    "",
    "| Check ID | Deskripsi Pemeriksaan | Jumlah Pelanggaran | Status |",
    "|---|---|---:|---|",
]

for cid, desc, q in CHECKS:
    res = list(g.query(q))
    cnt = len(res)
    total_violations += cnt
    status = "PASS (0 pelanggaran)" if cnt == 0 else f"FAIL ({cnt} pelanggaran)"
    md_lines.append(f"| `{cid}` | {desc} | {cnt} | {status} |")
    rows_csv.append({"check_id": cid, "description": desc, "violations": cnt, "status": status})
    print(f"{cid}: {cnt} violations -> {status}")
    for row in res[:5]:
        print("   sample:", row)

md_lines.extend([
    "",
    f"## Ringkasan Akhir",
    "",
    f"**Total Pelanggaran: {total_violations}** — "
    + ("Seluruh 7 pemeriksaan konsistensi SPARQL lulus tanpa pelanggaran (0 pelanggaran)." if total_violations == 0 else "Ditemukan pelanggaran."),
])

with open("v2/validation/sparql_consistency_report.md", "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines) + "\n")

with open("v2/validation/sparql_results.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["check_id", "description", "violations", "status"])
    w.writeheader()
    w.writerows(rows_csv)

if total_violations > 0:
    raise SystemExit(1)

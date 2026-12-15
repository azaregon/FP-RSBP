import csv

def read_csv(name):
    with open(f"v2/import/{name}", "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def esc(s):
    return s.replace("\\", "\\\\").replace("'", "\\'")

lines = [
    "// ============================================================================",
    "// Study Path Planner v2 - Standalone Seed Script (Generated from v2/import/*.csv)",
    "// ============================================================================",
    "",
    "CREATE CONSTRAINT course_code_unique IF NOT EXISTS FOR (c:Course) REQUIRE c.code IS UNIQUE;",
    "CREATE CONSTRAINT skill_id_unique IF NOT EXISTS FOR (k:Skill) REQUIRE k.id IS UNIQUE;",
    "CREATE CONSTRAINT profession_id_unique IF NOT EXISTS FOR (j:Profession) REQUIRE j.id IS UNIQUE;",
    "CREATE CONSTRAINT topic_id_unique IF NOT EXISTS FOR (t:Topic) REQUIRE t.id IS UNIQUE;",
    "CREATE CONSTRAINT student_id_unique IF NOT EXISTS FOR (s:Student) REQUIRE s.id IS UNIQUE;",
    "CREATE CONSTRAINT job_id_unique IF NOT EXISTS FOR (jp:JobPosting) REQUIRE jp.id IS UNIQUE;",
    "",
    "// 1. Courses",
]

for r in read_csv("courses.csv"):
    lines.append(
        f"MERGE (:Course {{code: '{esc(r['code'])}'}})"
        f" SET c_tmp = 1;"
    )
# Cleaner: MERGE (c:Course {code: ...}) SET ...
lines = lines[:-len(read_csv("courses.csv"))]
for r in read_csv("courses.csv"):
    lines.append(
        f"MERGE (c:Course {{code: '{esc(r['code'])}'}}) "
        f"SET c.name = '{esc(r['name'])}', c.credits = {r['credits']}, c.semester = {r['semester']}, "
        f"c.type = '{esc(r['type'])}', c.min_semester = {r['min_semester']}, c.min_credits = {r['min_credits']};"
    )

lines.append("\n// 2. Topics")
for r in read_csv("topics.csv"):
    lines.append(f"MERGE (t:Topic {{id: '{esc(r['id'])}'}}) SET t.name = '{esc(r['name'])}';")

lines.append("\n// 3. Skills & PART_OF")
for r in read_csv("skills.csv"):
    lines.append(
        f"MERGE (k:Skill {{id: '{esc(r['id'])}'}}) "
        f"SET k.name = '{esc(r['name'])}', k.pref_label = '{esc(r['pref_label'])}', "
        f"k.alt_labels = '{esc(r['alt_labels'])}', k.esco_uri = '{esc(r['esco_uri'])}';"
    )
    lines.append(
        f"MATCH (k:Skill {{id: '{esc(r['id'])}'}}), (t:Topic {{id: '{esc(r['topic_id'])}'}}) MERGE (k)-[:PART_OF]->(t);"
    )

lines.append("\n// 4. Professions")
for r in read_csv("professions.csv"):
    lines.append(f"MERGE (j:Profession {{id: '{esc(r['id'])}'}}) SET j.name = '{esc(r['name'])}', j.esco_code = '{esc(r['esco_code'])}';")

lines.append("\n// 5. Students")
for r in read_csv("students.csv"):
    lines.append(
        f"MERGE (s:Student {{id: '{esc(r['id'])}'}}) "
        f"SET s.name = '{esc(r['name'])}', s.semester = {r['current_semester']}, s.max_credits = {r['max_credits']};"
    )

lines.append("\n// 6. JobPostings (NOT ACTUAL)")
for r in read_csv("job_postings.csv"):
    is_act = "true" if r["is_actual"] == "true" else "false"
    lines.append(
        f"MERGE (jp:JobPosting {{id: '{esc(r['id'])}'}}) "
        f"SET jp.title = '{esc(r['title'])}', jp.company = '{esc(r['company'])}', "
        f"jp.source_url = '{esc(r['source_url'])}', jp.posted_date = '{esc(r['posted_date'])}', "
        f"jp.location = '{esc(r['location'])}', jp.is_actual = {is_act};"
    )

lines.append("\n// 7. Prerequisites")
for r in read_csv("prerequisites.csv"):
    lines.append(
        f"MATCH (a:Course {{code: '{esc(r['prereq_code'])}'}}), (b:Course {{code: '{esc(r['course_code'])}'}}) "
        f"MERGE (a)-[r:PREREQUISITE_OF]->(b) SET r.min_grade = '{esc(r['min_grade'])}', r.logic_group = '{esc(r['logic_group'])}';"
    )

lines.append("\n// 8. Course -> Topic (COVERS)")
for r in read_csv("course_topics.csv"):
    lines.append(f"MATCH (c:Course {{code: '{esc(r['course_code'])}'}}), (t:Topic {{id: '{esc(r['topic_id'])}'}}) MERGE (c)-[:COVERS]->(t);")

lines.append("\n// 9. Course -> Skill (TEACHES_SKILL)")
for r in read_csv("teaches_skill.csv"):
    lines.append(f"MATCH (c:Course {{code: '{esc(r['course_code'])}'}}), (k:Skill {{id: '{esc(r['skill_id'])}'}}) MERGE (c)-[:TEACHES_SKILL]->(k);")

lines.append("\n// 10. Skill -> Profession (REQUIRED_FOR)")
for r in read_csv("required_for.csv"):
    lines.append(
        f"MATCH (k:Skill {{id: '{esc(r['skill_id'])}'}}), (j:Profession {{id: '{esc(r['profession_id'])}'}}) "
        f"MERGE (k)-[r:REQUIRED_FOR]->(j) SET r.importance = '{esc(r['importance'])}', r.weight = {r['weight']};"
    )

lines.append("\n// 11. Transcripts (PASSED / FAILED)")
for r in read_csv("transcripts.csv"):
    rel = "PASSED" if r["status"] == "PASSED" else "FAILED"
    lines.append(
        f"MATCH (s:Student {{id: '{esc(r['student_id'])}'}}), (c:Course {{code: '{esc(r['course_code'])}'}}) "
        f"MERGE (s)-[r:{rel}]->(c) SET r.grade = '{esc(r['grade'])}';"
    )

lines.append("\n// 12. JobPosting Relationships")
for r in read_csv("job_requires_skill.csv"):
    lines.append(
        f"MATCH (jp:JobPosting {{id: '{esc(r['job_id'])}'}}), (k:Skill {{id: '{esc(r['skill_id'])}'}}) "
        f"MERGE (jp)-[r:REQUIRES_SKILL]->(k) SET r.weight = {r['weight']};"
    )
for r in read_csv("job_for_profession.csv"):
    lines.append(
        f"MATCH (jp:JobPosting {{id: '{esc(r['job_id'])}'}}), (j:Profession {{id: '{esc(r['profession_id'])}'}}) "
        f"MERGE (jp)-[:FOR_PROFESSION]->(j);"
    )

with open("v2/cypher/00_standalone_seed.cypher", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print(f"Generated v2/cypher/00_standalone_seed.cypher ({len(lines)} lines).")

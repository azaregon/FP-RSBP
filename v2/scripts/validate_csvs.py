import csv
from collections import defaultdict, deque

def read_csv(name):
    with open(f"v2/import/{name}", "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

courses = read_csv("courses.csv")
topics = read_csv("topics.csv")
skills = read_csv("skills.csv")
professions = read_csv("professions.csv")
students = read_csv("students.csv")
prereqs = read_csv("prerequisites.csv")
ctopics = read_csv("course_topics.csv")
tskills = read_csv("teaches_skill.csv")
req_for = read_csv("required_for.csv")
transcripts = read_csv("transcripts.csv")
jobs = read_csv("job_postings.csv")
job_skills = read_csv("job_requires_skill.csv")
job_prof = read_csv("job_for_profession.csv")

course_ids = {c["code"] for c in courses}
topic_ids = {t["id"] for t in topics}
skill_ids = {s["id"] for s in skills}
prof_ids = {p["id"] for p in professions}
student_ids = {s["id"] for s in students}
job_ids = {j["id"] for j in jobs}

errors = []
for r in prereqs:
    if r["prereq_code"] not in course_ids:
        errors.append(f"Missing prereq_code: {r['prereq_code']}")
    if r["course_code"] not in course_ids:
        errors.append(f"Missing course_code in prereqs: {r['course_code']}")
for r in ctopics:
    if r["course_code"] not in course_ids:
        errors.append(f"Missing course_code in course_topics: {r['course_code']}")
    if r["topic_id"] not in topic_ids:
        errors.append(f"Missing topic_id in course_topics: {r['topic_id']}")
for r in tskills:
    if r["course_code"] not in course_ids:
        errors.append(f"Missing course_code in teaches_skill: {r['course_code']}")
    if r["skill_id"] not in skill_ids:
        errors.append(f"Missing skill_id in teaches_skill: {r['skill_id']}")
for r in req_for:
    if r["skill_id"] not in skill_ids:
        errors.append(f"Missing skill_id in required_for: {r['skill_id']}")
    if r["profession_id"] not in prof_ids:
        errors.append(f"Missing profession_id in required_for: {r['profession_id']}")
for r in transcripts:
    if r["student_id"] not in student_ids:
        errors.append(f"Missing student_id in transcripts: {r['student_id']}")
    if r["course_code"] not in course_ids:
        errors.append(f"Missing course_code in transcripts: {r['course_code']}")
for r in skills:
    if r["topic_id"] not in topic_ids:
        errors.append(f"Missing topic_id in skills: {r['topic_id']}")
    if not r["esco_uri"].startswith("http://data.europa.eu/esco/skill/"):
        errors.append(f"Invalid esco_uri in skills: {r['id']} -> {r['esco_uri']}")
for r in job_skills:
    if r["job_id"] not in job_ids or r["skill_id"] not in skill_ids:
        errors.append(f"Invalid job_requires_skill: {r}")
for r in job_prof:
    if r["job_id"] not in job_ids or r["profession_id"] not in prof_ids:
        errors.append(f"Invalid job_for_profession: {r}")

# Coverage checks
covered_courses = {r["course_code"] for r in ctopics}
skilled_courses = {r["course_code"] for r in tskills}
if course_ids - covered_courses:
    errors.append(f"Courses without topic: {sorted(course_ids - covered_courses)}")
if course_ids - skilled_courses:
    errors.append(f"Courses without skill: {sorted(course_ids - skilled_courses)}")

# DAG / cycle check
adj = defaultdict(list)
indeg = {cid: 0 for cid in course_ids}
for r in prereqs:
    adj[r["prereq_code"]].append(r["course_code"])
    indeg[r["course_code"]] += 1

q = deque([c for c, d in indeg.items() if d == 0])
visited = 0
while q:
    u = q.popleft()
    visited += 1
    for v in adj[u]:
        indeg[v] -= 1
        if indeg[v] == 0:
            q.append(v)

if visited != len(course_ids):
    errors.append(f"CYCLE DETECTED! Visited {visited}/{len(course_ids)} nodes.")

print(f"Courses: {len(courses)}, Topics: {len(topics)}, Skills: {len(skills)}, Professions: {len(professions)}")
print(f"Prereqs: {len(prereqs)}, CourseTopics: {len(ctopics)}, TeachesSkill: {len(tskills)}, Jobs: {len(jobs)}")
print(f"Cycle check: {'0 cycles (DAG valid)' if visited == len(course_ids) else 'FAILED'}")
if errors:
    print("ERRORS:")
    for e in errors:
        print(" -", e)
    raise SystemExit(1)
else:
    print("ALL CSV INTEGRITY CHECKS PASSED (0 errors).")

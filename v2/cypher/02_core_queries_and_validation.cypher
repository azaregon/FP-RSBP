// ============================================================================
// Study Path Planner v2 - Core Reasoning, Validation & Job Demand Queries
// ============================================================================

// GATE CHECK 1: Verify zero prerequisite cycles (DAG check)
MATCH path = (c:Course)-[:PREREQUISITE_OF*1..]->(c)
RETURN c.code AS cycle_node, [n IN nodes(path) | n.code] AS cycle_path;

// Q1. Courses a profession needs (Full prerequisite closure)
MATCH (j:Profession {name: 'Data Scientist'})<-[:REQUIRED_FOR]-(:Skill)<-[:TEACHES_SKILL]-(c:Course)
MATCH (pre:Course)-[:PREREQUISITE_OF*0..]->(c)
RETURN DISTINCT pre.code AS code, pre.name AS course, pre.semester AS default_sem, pre.credits AS sks
ORDER BY default_sem, code;

// Q2. Earliest semester per course (Longest prerequisite chain)
MATCH path = (root:Course)-[:PREREQUISITE_OF*0..]->(c:Course)
WHERE NOT ()-[:PREREQUISITE_OF]->(root)
RETURN c.code AS code, c.name AS course, max(length(path)) + 1 AS earliest_semester
ORDER BY earliest_semester, code;

// Q3. Skill gap of a student (e.g., Rani -> Data Scientist)
// Passing grades per ITS Kurikulum 2023: A, AB, B, BC, C, D
MATCH (s:Student {id: 'STU_RANI'}), (j:Profession {name: 'Data Scientist'})<-[:REQUIRED_FOR]-(k:Skill)
WHERE NOT EXISTS {
    (s)-[p:PASSED]->(:Course)-[:TEACHES_SKILL]->(k)
    WHERE p.grade IN ['A', 'AB', 'B', 'BC', 'C', 'D']
}
RETURN k.id AS skill_id, k.name AS missing_skill, k.pref_label AS esco_label;

// Q4. Explainable course recommendations + blocked downstream status
MATCH (s:Student {id: 'STU_RANI'}), (j:Profession {name: 'Data Scientist'})<-[req:REQUIRED_FOR]-(k:Skill)<-[:TEACHES_SKILL]-(c:Course)
WHERE NOT EXISTS {
    (s)-[p:PASSED]->(:Course)-[:TEACHES_SKILL]->(k)
    WHERE p.grade IN ['A', 'AB', 'B', 'BC', 'C', 'D']
}
AND NOT (s)-[:PASSED]->(c)
OPTIONAL MATCH (s)-[:FAILED]->(failed:Course)-[:PREREQUISITE_OF*1..]->(c)
RETURN DISTINCT c.code AS recommended_course,
       c.name AS course_name,
       c.semester AS offered_semester,
       collect(DISTINCT k.name) AS closes_skills,
       collect(DISTINCT failed.name) AS blocked_by_failed_prereq
ORDER BY offered_semester, recommended_course;

// Q5. What-if delay simulation: What happens if a student fails a specific course?
MATCH (f:Course {code: 'EF234104'})-[path:PREREQUISITE_OF*1..]->(downstream:Course)
RETURN f.name AS failed_course,
       downstream.code AS blocked_code,
       downstream.name AS blocked_course,
       length(path) AS chain_depth,
       [n IN nodes(path) | n.name] AS dependency_chain
ORDER BY chain_depth, blocked_code;

// Q6. Complementary Knowledge Base Query: Top demanded skills from JobPostings per Profession
MATCH (j:Profession)<-[:FOR_PROFESSION]-(jp:JobPosting)-[r:REQUIRES_SKILL]->(k:Skill)
RETURN j.name AS profession,
       k.id AS skill_id,
       k.pref_label AS skill_label,
       count(DISTINCT jp) AS job_mentions,
       round(avg(r.weight), 2) AS avg_weight
ORDER BY profession, job_mentions DESC, avg_weight DESC;

// Q7. Administrative Gate Check (min_semester / min_credits for KP & Proposal TA)
MATCH (s:Student {id: 'STU_RANI'})
OPTIONAL MATCH (s)-[:PASSED]->(passed:Course)
WITH s, coalesce(sum(passed.credits), 0) AS earned_credits
MATCH (c:Course)
WHERE c.min_semester > 0 OR c.min_credits > 0
RETURN s.name AS student,
       s.semester AS current_semester,
       earned_credits,
       c.code AS gated_course,
       c.name AS course_name,
       c.min_semester AS req_min_semester,
       c.min_credits AS req_min_credits,
       (s.semester >= c.min_semester AND earned_credits >= c.min_credits) AS is_eligible;

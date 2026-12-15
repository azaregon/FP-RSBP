// ============================================================================
// Study Path Planner - Core Reasoning, Validation & Neo4j GDS Queries (Layer 2)
// Synced with PRD Section 7.4 & SWI-Prolog dual-grade semantics (skill >= B)
// ============================================================================

// GATE CHECK 1: Verify zero prerequisite cycles (DAG check)
MATCH path = (c:Course)-[:PREREQUISITE_OF*1..]->(c)
RETURN c.code AS cycle_node, [n IN nodes(path) | n.code] AS cycle_path;

// ----------------------------------------------------------------------------
// Q1. Profession Course Closure (All courses + transitive prerequisites)
// Params: $job (e.g., 'Data Scientist')
// ----------------------------------------------------------------------------
MATCH (j:Profession {name: coalesce($job, 'Data Scientist')})<-[:REQUIRED_FOR]-(:Skill)<-[:TEACHES_SKILL]-(c:Course)
MATCH (pre:Course)-[:PREREQUISITE_OF*0..]->(c)
RETURN DISTINCT pre.code AS code,
       pre.name AS course,
       pre.semester AS default_sem,
       pre.credits AS sks,
       pre.type AS category
ORDER BY default_sem, code;

// ----------------------------------------------------------------------------
// Q2 (Plain Cypher Fallback). Earliest semester per course (Longest prereq chain)
// ----------------------------------------------------------------------------
MATCH path = (root:Course)-[:PREREQUISITE_OF*0..]->(c:Course)
WHERE NOT ()-[:PREREQUISITE_OF]->(root)
RETURN c.code AS code,
       c.name AS course,
       max(length(path)) + 1 AS earliest_semester
ORDER BY earliest_semester, code;

// ----------------------------------------------------------------------------
// Q2-GDS (Neo4j Graph Data Science). DAG Longest Path for earliest semester
// Requires Neo4j GDS plugin enabled (bundled in docker-compose.yml)
// ----------------------------------------------------------------------------
// Step A: Project prerequisite DAG (drop first if already projected)
// CALL gds.graph.drop('prereq_dag', false);
// CALL gds.graph.project('prereq_dag', 'Course', 'PREREQUISITE_OF');
//
// Step B: Stream longest path depths
// CALL gds.dag.longestPath.stream('prereq_dag')
// YIELD targetNode, totalCost
// WITH gds.util.asNode(targetNode) AS c, toInteger(totalCost) + 1 AS earliest_semester
// RETURN c.code AS code, c.name AS course, max(earliest_semester) AS earliest_semester
// ORDER BY earliest_semester, code;

// ----------------------------------------------------------------------------
// Q3. Grade-Aware Student Skill Gap (Matches SWI-Prolog `has_skill` & `gap`)
// Params: $sid (e.g., 'STU_RANI'), $job (e.g., 'Data Scientist'),
//         $skill_grades (default ['A', 'AB', 'B'])
// ----------------------------------------------------------------------------
MATCH (s:Student {id: coalesce($sid, 'STU_RANI')}),
      (j:Profession {name: coalesce($job, 'Data Scientist')})<-[req:REQUIRED_FOR]-(k:Skill)
WHERE NOT EXISTS {
    (s)-[p:PASSED]->(:Course)-[:TEACHES_SKILL]->(k)
    WHERE p.grade IN coalesce($skill_grades, ['A', 'AB', 'B'])
}
RETURN k.id AS skill_id,
       k.name AS missing_skill,
       req.importance AS importance,
       req.weight AS weight
ORDER BY req.weight DESC, k.id;

// ----------------------------------------------------------------------------
// Q4. Explainable Course Recommendations + Full Provenance & Blocked Status
// Params: $sid, $job, $skill_grades
// ----------------------------------------------------------------------------
MATCH (s:Student {id: coalesce($sid, 'STU_RANI')}),
      (j:Profession {name: coalesce($job, 'Data Scientist')})<-[req:REQUIRED_FOR]-(k:Skill)<-[t:TEACHES_SKILL]-(c:Course)
WHERE NOT EXISTS {
    (s)-[p:PASSED]->(:Course)-[:TEACHES_SKILL]->(k)
    WHERE p.grade IN coalesce($skill_grades, ['A', 'AB', 'B'])
}
AND NOT (s)-[:PASSED]->(c)
OPTIONAL MATCH (pre:Course)-[:PREREQUISITE_OF*1..]->(c)
OPTIONAL MATCH (s)-[:FAILED]->(failed:Course)-[:PREREQUISITE_OF*1..]->(c)
RETURN DISTINCT c.code AS recommended_course,
       c.name AS course_name,
       c.semester AS offered_semester,
       c.type AS category,
       collect(DISTINCT {
           skill_id: k.id,
           skill_name: k.name,
           importance: req.importance,
           weight: req.weight,
           teach_source: coalesce(t.source, 'RPS ' + c.code),
           required_source: coalesce(req.source, 'ESCO v1.2.1 & ID Job Postings')
       }) AS skill_provenance,
       collect(DISTINCT pre.code) AS transitive_prereqs,
       collect(DISTINCT failed.code) AS blocked_by_failed_prereq
ORDER BY offered_semester, recommended_course;

// ----------------------------------------------------------------------------
// Q5-A. Bottleneck Centrality (Downstream reach count — fallback for GDS betweenness)
// ----------------------------------------------------------------------------
MATCH (c:Course)
OPTIONAL MATCH (c)-[:PREREQUISITE_OF*1..]->(downstream:Course)
WITH c, count(DISTINCT downstream) AS downstream_count
RETURN c.code AS code,
       c.name AS course,
       c.semester AS default_semester,
       downstream_count,
       (downstream_count >= 4) AS is_bottleneck
ORDER BY downstream_count DESC, c.code;

// Q5-GDS (Betweenness centrality on 'prereq_dag' projection):
// CALL gds.betweenness.stream('prereq_dag')
// YIELD nodeId, score
// WITH gds.util.asNode(nodeId) AS c, score
// RETURN c.code AS code, c.name AS course, round(score, 3) AS betweenness_score
// ORDER BY betweenness_score DESC, c.code;

// ----------------------------------------------------------------------------
// Q5-B. What-If Delay Cascade Simulation (Failed course -> downstream chains)
// Params: $failed_code (e.g., 'EF234103')
// ----------------------------------------------------------------------------
MATCH (f:Course {code: coalesce($failed_code, 'EF234103')})-[path:PREREQUISITE_OF*1..]->(downstream:Course)
RETURN f.code AS failed_code,
       f.name AS failed_course,
       downstream.code AS blocked_code,
       downstream.name AS blocked_course,
       length(path) AS chain_depth,
       [n IN nodes(path) | n.code] AS dependency_chain_codes,
       [n IN nodes(path) | n.name] AS dependency_chain_names
ORDER BY chain_depth, blocked_code;

// ----------------------------------------------------------------------------
// Q6. Semantic Topic Hierarchy Traversal (IS_A + PART_OF + COVERS)
// Params: $topic_id (e.g., 'ICV')
// ----------------------------------------------------------------------------
MATCH (root:Topic {id: coalesce($topic_id, 'ICV')})
OPTIONAL MATCH (sub:Topic)-[:IS_A*0..]->(root)
WITH root, collect(DISTINCT sub) + [root] AS topic_group
UNWIND topic_group AS t
OPTIONAL MATCH (k:Skill)-[:PART_OF]->(t)
OPTIONAL MATCH (c:Course)-[:COVERS]->(t)
RETURN root.id AS root_topic_id,
       root.name AS root_topic_name,
       collect(DISTINCT {id: t.id, name: t.name}) AS topics,
       collect(DISTINCT {id: k.id, name: k.name, esco_uri: k.esco_uri}) AS skills,
       collect(DISTINCT {code: c.code, name: c.name, semester: c.semester, type: c.type}) AS courses;

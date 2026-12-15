export type Grade = 'A' | 'AB' | 'B' | 'BC' | 'C' | 'D' | 'E';
export type GradeOrIP = Grade | 'IP';
export type OfferedTerm = 'odd' | 'even' | 'both';
export type CourseCategory = 'core' | 'elective';
export type PlannerEngine = 'z3' | 'greedy' | 'mock';
export type WorkloadStrategy = 'finish_fast' | 'balanced' | 'light_final_year';
export type Religion = 'islam' | 'kristen' | 'katolik' | 'hindu' | 'buddha' | 'khonghucu';

export const GRADES: Grade[] = ['A', 'AB', 'B', 'BC', 'C', 'D', 'E'];

export interface ComponentStatus {
  status: 'ok' | 'mock' | 'unavailable' | 'fallback';
  detail: string;
}

export interface HealthResponse {
  status: 'ok' | 'degraded';
  reasoning_mode: 'mock' | 'live';
  components: Record<string, ComponentStatus>;
  graph_stats: Record<string, number>;
}

export interface CourseCatalogItem {
  code: string;
  name: string;
  credits: number;
  default_semester: number;
  category: CourseCategory;
  offered_term: OfferedTerm;
  prerequisites: string[];
  prereq_expr: string | null;
  topics: string[];
  skills: string[];
  earliest_semester: number;
  downstream_count: number;
  is_bottleneck: boolean;
  source: string;
}

export interface SkillCatalogItem {
  id: string;
  name: string;
  display_name: string;
  esco_uri: string;
  topic_id: string;
  source: string;
}

export interface ProfessionSkillRequirement {
  skill_id: string;
  skill_name: string;
  display_name: string;
  importance: 'essential' | 'optional';
  esco_weight: number;
  job_freq_count: number;
  combined_weight: number;
  source: string;
}

export interface ProfessionCatalogItem {
  id: string;
  name: string;
  esco_code: string;
  source: string;
  required_skills: ProfessionSkillRequirement[];
}

export interface TopicNode {
  id: string;
  name: string;
  parent_topic_id: string | null;
  children: TopicNode[];
  skill_count: number;
  course_count: number;
}

export interface TranscriptEntry {
  course_code: string;
  grade: Grade;
  semester?: number | null;
  status?: 'PASSED' | 'FAILED' | 'IN_PROGRESS' | null;
}

export interface StudentPreset {
  id: string;
  name: string;
  description: string;
  current_semester: number;
  max_credits: number;
  suggested_profession: string;
  transcript: TranscriptEntry[];
}

export interface CatalogResponse {
  courses: CourseCatalogItem[];
  skills: SkillCatalogItem[];
  professions: ProfessionCatalogItem[];
  topics: TopicNode[];
  presets: StudentPreset[];
}

export interface UnavailableOffering {
  course_code: string;
  semester: number;
}

export interface PlanOptions {
  skill_threshold: Grade;
  pass_threshold: Grade;
  enforce_term_parity: boolean;
  planner_engine: PlannerEngine;
  max_semester: number;
  retake_weak_courses: string[];
  secondary_profession: string | null;
  unavailable_offerings: UnavailableOffering[];
  allow_final_year_coreq: boolean;
  min_total_sks: number | null;
  min_elective_sks: number | null;
  workload_strategy: WorkloadStrategy;
  pinned_courses: string[];
  excluded_courses: string[];
  internship_semester: number | null;
  internship_sks_cap: number;
  max_heavy_courses_per_sem: number | null;
}

export interface PlanGenerateRequest {
  current_semester: number;
  transcript: TranscriptEntry[];
  target_profession: string | null;
  target_topic: string | null;
  religion: Religion;
  semester_sks_caps: Record<number, number>;
  default_max_sks: number;
  options: PlanOptions;
}

export interface PlannedCourse {
  code: string;
  name: string;
  credits: number;
  default_semester: number;
  offered_term: OfferedTerm;
  category: CourseCategory;
  is_retake: boolean;
  is_recommended_elective: boolean;
  is_bottleneck: boolean;
  is_overflow: boolean;
  utility_score: number;
  closes_skills: string[];
  prerequisites: string[];
  downstream_count: number;
  reason_tag: string;
}

export interface PlannedSemester {
  semester: number;
  term_parity: 'odd' | 'even';
  term_label: string;
  sks_used: number;
  sks_cap: number;
  is_overflow: boolean;
  courses: PlannedCourse[];
}

export interface SkillPathEvidence {
  skill_id: string;
  skill_name: string;
  display_name: string;
  teach_level: 'introduced' | 'practised' | 'mastered';
  teach_source: string;
  advisor_reviewed: boolean;
  profession_id: string | null;
  profession_name: string | null;
  importance: 'essential' | 'optional' | null;
  combined_weight: number | null;
  job_freq_count: number | null;
  required_source: string | null;
}

export interface PrereqChainStep {
  from_code: string;
  from_name: string;
  to_code: string;
  to_name: string;
  status: 'passed' | 'failed' | 'planned' | 'missing';
  source: string;
}

export interface CourseExplanation {
  course_code: string;
  course_name: string;
  summary: string;
  role: 'core' | 'recommended_elective' | 'retake' | 'topic_elective';
  utility_score: number;
  prereq_chain: PrereqChainStep[];
  skill_paths: SkillPathEvidence[];
  sources: string[];
}

export interface SkillStatusItem {
  skill_id: string;
  skill_name: string;
  display_name: string;
  importance: 'essential' | 'optional';
  combined_weight: number;
  esco_uri: string;
  via_course_code: string | null;
  via_course_name: string | null;
  grade: Grade | null;
  candidate_courses: string[];
}

export interface SkillSummary {
  mastered: SkillStatusItem[];
  weak: SkillStatusItem[];
  missing: SkillStatusItem[];
  readiness_pct: number;
  essential_covered_pct: number;
  projected_readiness_pct: number;
}

export interface RemediationHint {
  action_type: 'raise_sks_cap' | 'extend_horizon' | 'disable_term_parity' | 'enable_coreq_waiver';
  label: string;
  description: string;
  params: Record<string, unknown>;
}

export interface CoreqWarning {
  course_code: string;
  course_name: string;
  prereq_code: string;
  prereq_name: string;
  semester: number;
  message: string;
}

export interface CareerPivotCost {
  profession_id: string;
  profession_name: string;
  current_readiness_pct: number;
  remaining_elective_sks: number;
  matching_electives_taken: string[];
}

export interface MultiTrackAdvisory {
  detected: boolean;
  active_professions: string[];
  cross_track_electives_taken: string[];
  summary: string;
  pivot_costs: CareerPivotCost[];
}

export interface UnsatDiagnostics {
  is_infeasible: boolean;
  summary: string;
  unsat_core_ids: string[];
  human_reasons: string[];
  unscheduled_courses: string[];
  remediation_hints: RemediationHint[];
}

export interface BlockedCourseInfo {
  failed_course_code: string;
  failed_course_name: string;
  blocked_course_code: string;
  blocked_course_name: string;
  chain_depth: number;
  dependency_chain: string[];
  dependency_chain_names: string[];
  mode: 'fail' | 'skip';
}

export interface ReasoningTrace {
  provider: string;
  engine_used: string;
  solve_time_ms: number;
  prolog_derivations: string[];
  sympy_cnf_clauses: string[];
  cypher_queries: string[];
  notes: string[];
}

export interface PlanGenerateResponse {
  status: 'optimal' | 'infeasible' | 'extended';
  current_semester: number;
  target_profession: { id: string; name: string; esco_code: string } | null;
  secondary_profession: { id: string; name: string; esco_code: string } | null;
  target_topic: { id: string; name: string } | null;
  semesters: PlannedSemester[];
  explanations: Record<string, CourseExplanation>;
  skill_summary: SkillSummary;
  blocked_courses: BlockedCourseInfo[];
  coreq_warnings: CoreqWarning[];
  multi_track_advisory: MultiTrackAdvisory | null;
  unsat_diagnostics: UnsatDiagnostics | null;
  extended_plan: PlannedSemester[] | null;
  reasoning_trace: ReasoningTrace;
}

export interface SimulatedFailure {
  course_code: string;
  mode: 'fail' | 'skip' | 'unavailable';
  semester?: number | null;
}

export interface WhatIfRequest extends PlanGenerateRequest {
  simulated_failures: SimulatedFailure[];
  ips_sks_penalty?: number;
  next_semester_sks_cap_override?: number | null;
}

export interface CourseSemesterDiff {
  course_code: string;
  course_name: string;
  baseline_semester: number | null;
  revised_semester: number | null;
  delta_semesters: number | null;
  change_type: 'delayed' | 'retake_added' | 'moved_earlier' | 'dropped' | 'added' | 'unchanged';
}

export interface WhatIfResponse {
  baseline_status: 'optimal' | 'infeasible' | 'extended';
  revised_status: 'optimal' | 'infeasible' | 'extended';
  simulated_failures: SimulatedFailure[];
  blocked_courses: BlockedCourseInfo[];
  baseline_graduation_semester: number;
  revised_graduation_semester: number;
  graduation_delay_semesters: number;
  next_semester_cap_before: number | null;
  next_semester_cap_after: number | null;
  coreq_warnings: CoreqWarning[];
  baseline_vs_revised_diff: CourseSemesterDiff[];
  baseline_plan: PlannedSemester[];
  revised_plan: PlannedSemester[];
  unsat_diagnostics: UnsatDiagnostics | null;
  reasoning_trace: ReasoningTrace;
}

export interface ReadinessCompareRequest {
  transcript: TranscriptEntry[];
  current_semester: number;
  skill_threshold: Grade;
  pass_threshold: Grade;
}

export interface ProfessionReadinessCard {
  profession_id: string;
  profession_name: string;
  esco_code: string;
  readiness_pct: number;
  essential_covered_pct: number;
  mastered_skills: SkillStatusItem[];
  weak_skills: SkillStatusItem[];
  missing_skills: SkillStatusItem[];
  recommended_electives: CourseCatalogItem[];
  unique_electives: string[];
}

export interface PairwiseCourseDiff {
  profession_a_id: string;
  profession_a_name: string;
  profession_b_id: string;
  profession_b_name: string;
  only_in_a: string[];
  only_in_b: string[];
  symmetric_diff_count: number;
  meets_target: boolean;
}

export interface ReadinessCompareResponse {
  professions: ProfessionReadinessCard[];
  pairwise_course_diff_matrix: PairwiseCourseDiff[];
}

export interface TopicSkillDetail {
  id: string;
  name: string;
  display_name: string;
  esco_uri: string;
  topic_id: string;
  status: 'mastered' | 'weak' | 'missing' | 'unassessed';
  professions: string[];
}

export interface TopicCourseDetail {
  code: string;
  name: string;
  credits: number;
  default_semester: number;
  offered_term: OfferedTerm;
  category: CourseCategory;
  prerequisite_depth: number;
  prerequisites: string[];
  teaches_skills: string[];
  student_status: 'passed' | 'weak' | 'failed' | 'eligible' | 'locked';
}

export interface TopicExploreResponse {
  topic: TopicNode;
  subtopics: TopicNode[];
  skills: TopicSkillDetail[];
  courses: TopicCourseDetail[];
}

export interface GraphNode {
  id: string;
  label: string;
  node_type: 'course' | 'target_course' | 'prereq' | 'skill' | 'profession' | 'topic';
  metadata: Record<string, unknown>;
}

export interface GraphEdge {
  id: string;
  source: string;
  target: string;
  relation: 'PREREQUISITE_OF' | 'TEACHES_SKILL' | 'REQUIRED_FOR' | 'COVERS' | 'PART_OF';
  label: string;
  provenance: string;
  metadata: Record<string, unknown>;
}

export interface CourseGraphResponse {
  course_code: string;
  course_name: string;
  profession_id: string | null;
  nodes: GraphNode[];
  edges: GraphEdge[];
  summary: string;
}

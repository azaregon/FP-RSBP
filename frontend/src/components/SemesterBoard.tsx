import { useState } from 'react';
import { ChevronDown, ChevronRight } from 'lucide-react';
import type { PlanGenerateResponse, PlannedCourse, RemediationHint } from '../types/api';

interface SemesterBoardProps {
  plan: PlanGenerateResponse | null;
  planDirty: boolean;
  loading: boolean;
  onRegenerate: () => void;
  onInspectCourse: (courseCode: string) => void;
  onQuickWhatIf: (courseCode: string, mode: 'fail' | 'skip') => void;
  onApplyRemediation: (hint: RemediationHint) => void;
  retakeWeakCourses: string[];
  onToggleWeakRetake: (courseCode: string) => void;
  onBackToBuilder: () => void;
}

export function SemesterBoard({
  plan,
  planDirty,
  loading,
  onRegenerate,
  onInspectCourse,
  onQuickWhatIf,
  onApplyRemediation,
  retakeWeakCourses,
  onToggleWeakRetake,
  onBackToBuilder,
}: SemesterBoardProps) {
  const [diagOpen, setDiagOpen] = useState(false);

  if (!plan) {
    return (
      <div className="card-surface flex flex-col items-center justify-center rounded-xl px-6 py-16 text-center">
        <h2 className="text-base font-medium text-[#171717]">No study plan generated yet</h2>
        <p className="mt-1.5 max-w-md text-sm text-[#525252]">
          Pick a sample transcript in the sidebar or mark your completed courses to generate a prerequisite-valid schedule
        </p>
        <button
          type="button"
          onClick={onBackToBuilder}
          className="mt-5 inline-flex h-10 items-center rounded-lg bg-[#1d4ed8] px-4 text-sm font-medium text-white transition-colors duration-150 hover:bg-[#1e40af] active:scale-[0.98]"
        >
          Open transcript builder
        </button>
      </div>
    );
  }

  const displayedSemesters = plan.extended_plan ?? plan.semesters;
  const totalPlannedCourses = displayedSemesters.reduce((acc, s) => acc + s.courses.length, 0);
  const totalPlannedSks = displayedSemesters.reduce((acc, s) => acc + s.sks_used, 0);
  const electiveCount = displayedSemesters.reduce(
    (acc, s) => acc + s.courses.filter((c) => c.is_recommended_elective).length,
    0,
  );
  const lastActiveSemester = displayedSemesters.reduce(
    (max, s) => (s.courses.length > 0 ? Math.max(max, s.semester) : max),
    plan.current_semester,
  );
  const readinessGain = Math.max(
    0,
    Math.round((plan.skill_summary.projected_readiness_pct - plan.skill_summary.readiness_pct) * 10) / 10,
  );
  const targetLabel = plan.target_profession
    ? plan.secondary_profession
      ? `${plan.target_profession.name} + ${plan.secondary_profession.name}`
      : plan.target_profession.name
    : (plan.target_topic?.name ?? 'General Informatics');
  const overflowDelta = Math.max(0, lastActiveSemester - 8);

  return (
    <div className="space-y-5">
      {/* Page Header */}
      <header className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <h1 className="text-[28px] font-medium leading-[1.15] tracking-[-0.015em] text-[#171717]">
            Study plan <span className="font-normal text-[#737373]">{targetLabel}</span>
          </h1>
          <p className="mt-1 font-mono text-xs tabular text-[#737373]">
            Sem {plan.current_semester + 1}–{lastActiveSemester} · {totalPlannedSks} SKS ({totalPlannedCourses} courses, {electiveCount} electives) ·{' '}
            {plan.status === 'optimal'
              ? 'Optimal within Sem 8'
              : plan.status === 'extended'
                ? `Extended to Sem ${lastActiveSemester}`
                : 'Infeasible within constraints'}
          </p>
        </div>

        <div className="flex items-center gap-2">
          {planDirty && (
            <button
              type="button"
              disabled={loading}
              onClick={onRegenerate}
              className="inline-flex h-9 items-center rounded-lg bg-[#1d4ed8] px-3.5 text-sm font-medium text-white transition-colors duration-150 hover:bg-[#1e40af] active:scale-[0.98] disabled:opacity-60"
            >
              {loading ? 'Updating…' : 'Regenerate plan'}
            </button>
          )}
          <button
            type="button"
            onClick={onBackToBuilder}
            className="hairline inline-flex h-9 items-center rounded-lg bg-[#ffffff] px-3.5 text-sm font-medium text-[#525252] transition-colors duration-150 hover:bg-[#f4f4f5] hover:text-[#171717] active:scale-[0.98]"
          >
            Edit transcript
          </button>
        </div>
      </header>

      {planDirty && (
        <div
          className="card-surface flex flex-wrap items-center justify-between gap-3 rounded-xl px-4 py-2.5 text-xs"
          style={{ borderLeft: '3px solid #1d4ed8' }}
        >
          <span className="text-[#525252]">
            Transcript or target settings changed since this plan was generated
          </span>
          <button
            type="button"
            disabled={loading}
            onClick={onRegenerate}
            className="font-medium text-[#1e40af] hover:text-[#171717]"
          >
            Re-run planner now
          </button>
        </div>
      )}

      {/* Unified Compact Summary Strip: KPIs + Slide 14 Inference (Holds / Missing / Blocked) */}
      <section className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <div className="card-surface rounded-xl p-4">
          <div className="flex items-baseline justify-between">
            <span className="text-xs text-[#525252]">Readiness</span>
            <span className="font-mono text-xs tabular text-[#15803d]">
              +{readinessGain}% after plan
            </span>
          </div>
          <div className="mt-1.5 font-mono text-2xl font-medium leading-none tabular text-[#171717]">
            {plan.skill_summary.readiness_pct}%
          </div>
          <div className="mt-2 truncate text-xs text-[#737373]" title={plan.skill_summary.mastered.map((s) => s.display_name).join(', ')}>
            <span className="font-medium text-[#15803d]">Holds:</span>{' '}
            {plan.skill_summary.mastered.length > 0
              ? plan.skill_summary.mastered.map((s) => s.display_name).join(', ')
              : 'None yet'}
          </div>
        </div>

        <div className="card-surface rounded-xl p-4">
          <div className="flex items-baseline justify-between">
            <span className="text-xs text-[#525252]">Skill gaps</span>
            <span className="font-mono text-xs tabular text-[#1e40af]">
              {electiveCount} electives
            </span>
          </div>
          <div className="mt-1.5 font-mono text-2xl font-medium leading-none tabular text-[#171717]">
            {plan.skill_summary.missing.length}
          </div>
          <div className="mt-2 truncate text-xs text-[#737373]" title={plan.skill_summary.missing.map((s) => s.display_name).join(', ')}>
            <span className="font-medium text-[#1e40af]">Missing:</span>{' '}
            {plan.skill_summary.missing.length > 0
              ? plan.skill_summary.missing.map((s) => s.display_name).join(', ')
              : 'All covered'}
          </div>
        </div>

        <div className="card-surface rounded-xl p-4">
          <div className="flex items-baseline justify-between">
            <span className="text-xs text-[#525252]">Blocked downstream</span>
            <span className="font-mono text-xs tabular text-[#737373]">
              {plan.blocked_courses.length > 0 ? 'Retakes first' : 'Clear'}
            </span>
          </div>
          <div
            className={`mt-1.5 font-mono text-2xl font-medium leading-none tabular ${
              plan.blocked_courses.length > 0 ? 'text-[#b91c1c]' : 'text-[#171717]'
            }`}
          >
            {plan.blocked_courses.length}
          </div>
          <div
            className="mt-2 truncate text-xs text-[#737373]"
            title={plan.blocked_courses.map((b) => b.blocked_course_name).join(', ')}
          >
            <span className="font-medium text-[#b91c1c]">Blocked:</span>{' '}
            {plan.blocked_courses.length > 0
              ? plan.blocked_courses.map((b) => b.blocked_course_name).join(', ')
              : 'None'}
          </div>
        </div>

        <div className="card-surface rounded-xl p-4">
          <div className="flex items-baseline justify-between">
            <span className="text-xs text-[#525252]">Graduation horizon</span>
            <span
              className={`font-mono text-xs tabular ${
                overflowDelta > 0 ? 'text-[#b45309]' : 'text-[#15803d]'
              }`}
            >
              {overflowDelta > 0 ? `+${overflowDelta} vs Sem 8` : 'On track'}
            </span>
          </div>
          <div className="mt-1.5 font-mono text-2xl font-medium leading-none tabular text-[#171717]">
            Sem {lastActiveSemester}
          </div>
          <div className="mt-2 font-mono text-xs tabular text-[#737373]">
            {totalPlannedSks} SKS · {totalPlannedCourses} courses
          </div>
        </div>
      </section>

      {/* Compact Expandable Constraint Diagnostics Bar */}
      {plan.unsat_diagnostics && (
        <section
          className="card-surface rounded-xl px-4 py-3"
          style={{ borderLeft: '3px solid #b45309' }}
        >
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex min-w-0 flex-1 items-center gap-2 text-xs">
              <button
                type="button"
                onClick={() => setDiagOpen((o) => !o)}
                className="flex shrink-0 items-center gap-1.5 whitespace-nowrap font-medium text-[#171717] hover:text-[#1e40af]"
              >
                {diagOpen ? (
                  <ChevronDown size={14} strokeWidth={1.5} className="text-[#737373]" />
                ) : (
                  <ChevronRight size={14} strokeWidth={1.5} className="text-[#737373]" />
                )}
                <span>Unsat core</span>
              </button>
              <span className="text-[#171717]/20">·</span>
              <span className="truncate text-[#525252]">{plan.unsat_diagnostics.summary}</span>
            </div>

            <div className="flex flex-wrap items-center gap-1.5">
              {plan.unsat_diagnostics.remediation_hints.map((hint, idx) => (
                <button
                  key={idx}
                  type="button"
                  disabled={loading}
                  onClick={() => onApplyRemediation(hint)}
                  className="hairline h-7 rounded-md bg-[#fafafa] px-2.5 text-xs font-medium text-[#171717] transition-colors duration-150 hover:bg-[#f4f4f5] active:scale-[0.98] disabled:opacity-50"
                  title={hint.description}
                >
                  {hint.label}
                </button>
              ))}
            </div>
          </div>

          {diagOpen && (
            <div className="hairline-t mt-3 pt-3 text-xs text-[#525252]">
              <ul className="space-y-1">
                {plan.unsat_diagnostics.human_reasons.map((reason, idx) => (
                  <li key={idx}>· {reason}</li>
                ))}
              </ul>
              {plan.unsat_diagnostics.unsat_core_ids.length > 0 && (
                <div className="mt-2.5 flex flex-wrap items-center gap-1.5">
                  <span className="text-[#737373]">Core IDs</span>
                  {plan.unsat_diagnostics.unsat_core_ids.map((cid) => (
                    <span
                      key={cid}
                      className="rounded-[4px] bg-[#f4f4f5] px-1.5 py-0.5 font-mono text-[#525252]"
                    >
                      {cid}
                    </span>
                  ))}
                </div>
              )}
            </div>
          )}
        </section>
      )}

      {/* Final-Year Co-requisite Waiver Warning Banner */}
      {plan.coreq_warnings.length > 0 && (
        <section
          className="card-surface rounded-xl px-4 py-3 text-xs"
          style={{ borderLeft: '3px solid #b91c1c' }}
        >
          <div className="font-medium text-[#b91c1c]">
            Final-year co-requisite waiver active ({plan.coreq_warnings.length})
          </div>
          <ul className="mt-1 space-y-0.5 text-[#525252]">
            {plan.coreq_warnings.map((w, i) => (
              <li key={i}>· {w.message}</li>
            ))}
          </ul>
        </section>
      )}

      {/* Multi-Track / Cross-Profession Pivot Advisory */}
      {plan.multi_track_advisory?.detected && (
        <section
          className="card-surface rounded-xl px-4 py-3 text-xs"
          style={{ borderLeft: '3px solid #1d4ed8' }}
        >
          <span className="font-medium text-[#171717]">Multi-track overlap: </span>
          <span className="text-[#525252]">{plan.multi_track_advisory.summary}</span>
        </section>
      )}

      {/* Weak / Reviewable Skills Callout */}
      {plan.skill_summary.weak.length > 0 && (
        <section className="card-surface flex flex-wrap items-center justify-between gap-3 rounded-xl px-4 py-3 text-xs">
          <div className="text-[#525252]">
            <span className="font-medium text-[#171717]">Reviewable C–BC skills:</span> optional retake without blocking prerequisites
          </div>
          <div className="flex flex-wrap gap-2">
            {plan.skill_summary.weak.map((sk) => {
              const code = sk.via_course_code;
              const checked = code ? retakeWeakCourses.includes(code) : false;
              return (
                <div
                  key={sk.skill_id}
                  className="hairline flex items-center gap-2 rounded-lg bg-[#fafafa] px-2.5 py-1"
                >
                  <span className="font-medium text-[#171717]">{sk.display_name}</span>
                  {code && (
                    <span className="font-mono text-[#737373]">
                      {code} · {sk.grade}
                    </span>
                  )}
                  {code && (
                    <button
                      type="button"
                      onClick={() => onToggleWeakRetake(code)}
                      className={`h-6 rounded-[4px] px-2 font-medium transition-colors duration-150 ${
                        checked
                          ? 'bg-[#171717] text-white'
                          : 'hairline bg-[#ffffff] text-[#525252] hover:text-[#171717]'
                      }`}
                    >
                      {checked ? 'Retake on' : 'Retake'}
                    </button>
                  )}
                </div>
              );
            })}
          </div>
        </section>
      )}

      {/* Primary Moment: Ruled Semester Curriculum Matrix */}
      <section>
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
          <h2 className="text-base font-medium text-[#171717]">Semester schedule</h2>
          <div className="flex items-center gap-4 text-xs text-[#737373]">
            <span className="flex items-center gap-1.5">
              <span className="h-2 w-2 rounded-full bg-[#1d4ed8]" />
              Career elective
            </span>
            <span className="flex items-center gap-1.5">
              <span className="h-2 w-2 rounded-full bg-[#b91c1c]" />
              Retake
            </span>
            <span className="flex items-center gap-1.5">
              <span className="h-2 w-2 rounded-full bg-[#b45309]" />
              Bottleneck
            </span>
            <span className="flex items-center gap-1.5">
              <span className="h-2 w-2 rounded-full bg-[#a3a3a3]" />
              Core
            </span>
          </div>
        </div>

        <div className="custom-scroll overflow-x-auto pb-3">
          <div className="flex min-w-max items-start gap-4">
            {displayedSemesters.map((sem) => {
              const pct =
                sem.sks_cap > 0 ? Math.min(100, Math.round((sem.sks_used / sem.sks_cap) * 100)) : 0;
              const hasElective = sem.courses.some((c) => c.is_recommended_elective);
              const barColor = sem.is_overflow
                ? '#b45309'
                : hasElective
                  ? '#1d4ed8'
                  : '#171717';

              return (
                <div
                  key={sem.semester}
                  className="card-surface flex w-80 shrink-0 flex-col rounded-xl p-4"
                >
                  {/* Column Header */}
                  <div className="flex items-baseline justify-between gap-2">
                    <div className="flex items-baseline gap-2">
                      <h3 className="text-[15px] font-medium text-[#171717]">
                        Semester {sem.semester}
                      </h3>
                      <span className="text-xs text-[#737373]">
                        {sem.term_label}
                        {sem.is_overflow ? ' · Extended' : ''}
                      </span>
                    </div>
                    <span className="font-mono text-xs tabular text-[#525252]">
                      {sem.sks_used} / {sem.sks_cap} SKS
                    </span>
                  </div>

                  {/* Crisp 3px Credit Rule */}
                  <div className="mt-3 h-[3px] w-full overflow-hidden rounded-full bg-[#171717]/[0.08]">
                    <div
                      className="h-full rounded-full"
                      style={{ width: `${pct}%`, backgroundColor: barColor }}
                    />
                  </div>

                  {/* Ruled Course Items */}
                  <div className="mt-4 space-y-2">
                    {sem.courses.length === 0 ? (
                      <div className="rounded-lg border border-dashed border-[#171717]/10 px-3 py-6 text-center text-xs text-[#737373]">
                        No courses scheduled
                      </div>
                    ) : (
                      sem.courses.map((course) => (
                        <CourseLedgerItem
                          key={course.code}
                          course={course}
                          onInspect={() => onInspectCourse(course.code)}
                          onQuickWhatIf={(mode) => onQuickWhatIf(course.code, mode)}
                        />
                      ))
                    )}
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      </section>
    </div>
  );
}

function CourseLedgerItem({
  course,
  onInspect,
  onQuickWhatIf,
}: {
  course: PlannedCourse;
  onInspect: () => void;
  onQuickWhatIf: (mode: 'fail' | 'skip') => void;
}) {
  const dotColor = course.is_retake
    ? '#b91c1c'
    : course.is_recommended_elective
      ? '#1d4ed8'
      : course.is_bottleneck
        ? '#b45309'
        : '#a3a3a3';

  const leftRuleStyle = course.is_retake
    ? { borderLeft: '2px solid #b91c1c' }
    : course.is_recommended_elective
      ? { borderLeft: '2px solid #1d4ed8' }
      : undefined;

  const metaParts: string[] = [];
  if (course.is_retake) metaParts.push('Retake');
  else if (course.is_recommended_elective) {
    metaParts.push(`Elective · utility ${course.utility_score.toFixed(2)}`);
  } else metaParts.push('Core');
  if (course.is_bottleneck) metaParts.push(`${course.downstream_count} downstream`);

  return (
    <div
      style={leftRuleStyle}
      className="hairline rounded-lg bg-[#fafafa] p-3 transition-colors duration-150 hover:border-[#171717]/20 hover:bg-[#ffffff]"
    >
      <div className="flex items-center justify-between gap-2">
        <div className="flex items-center gap-2">
          <span
            className="h-1.5 w-1.5 shrink-0 rounded-full"
            style={{ backgroundColor: dotColor }}
          />
          <span className="rounded-[4px] bg-[#ffffff] px-1.5 py-0.5 font-mono text-xs tabular text-[#525252] ring-1 ring-[#171717]/[0.08]">
            {course.code}
          </span>
        </div>
        <span className="font-mono text-xs tabular text-[#737373]">{course.credits} SKS</span>
      </div>

      <div className="mt-2 text-sm font-medium leading-snug text-[#171717]">{course.name}</div>

      <div className="mt-2 flex items-center justify-between gap-2 text-xs">
        <span className="truncate text-[#737373]">{metaParts.join(' · ')}</span>
        <div className="flex shrink-0 items-center gap-2">
          <button
            type="button"
            onClick={onInspect}
            className="font-medium text-[#1e40af] transition-colors duration-150 hover:text-[#171717]"
          >
            Explain
          </button>
          <span className="text-[#171717]/20">|</span>
          <button
            type="button"
            onClick={() => onQuickWhatIf('fail')}
            className="text-[#737373] transition-colors duration-150 hover:text-[#b91c1c]"
          >
            Fail
          </button>
          <span className="text-[#171717]/20">|</span>
          <button
            type="button"
            onClick={() => onQuickWhatIf('skip')}
            className="text-[#737373] transition-colors duration-150 hover:text-[#b45309]"
          >
            Skip
          </button>
        </div>
      </div>
    </div>
  );
}

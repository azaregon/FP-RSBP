import { useMemo, useState } from 'react';
import { Plus, X } from 'lucide-react';
import type {
  CatalogResponse,
  SimulatedFailure,
  WhatIfResponse,
} from '../types/api';

interface WhatIfSimulatorProps {
  catalog: CatalogResponse;
  currentSemester: number;
  inProgressCodes: string[];
  simulations: SimulatedFailure[];
  onChangeSimulations: (next: SimulatedFailure[]) => void;
  ipsSksPenalty: number;
  onChangeIpsSksPenalty: (penalty: number) => void;
  result: WhatIfResponse | null;
  loading: boolean;
  onRunSimulation: (overrideSims?: SimulatedFailure[]) => void;
}

const QUICK_BOTTLENECKS = [
  { code: 'EF234103', label: 'Aljabar Linear' },
  { code: 'EF234303', label: 'Jaringan Komputer' },
  { code: 'EF234406', label: 'Pembelajaran Mesin' },
  { code: 'EF234615', label: 'Kerja Praktik' },
];

export function WhatIfSimulator({
  catalog,
  currentSemester,
  inProgressCodes,
  simulations,
  onChangeSimulations,
  ipsSksPenalty,
  onChangeIpsSksPenalty,
  result,
  loading,
  onRunSimulation,
}: WhatIfSimulatorProps) {
  const [selectedCode, setSelectedCode] = useState('EF234303');
  const [selectedMode, setSelectedMode] = useState<'fail' | 'skip' | 'unavailable'>('fail');
  const [viewMode, setViewMode] = useState<'diff' | 'timeline'>('diff');

  const courseByCode = useMemo(
    () => new Map(catalog.courses.map((c) => [c.code, c])),
    [catalog.courses],
  );

  const addSimulation = () => {
    if (!selectedCode) return;
    const filtered = simulations.filter((s) => s.course_code !== selectedCode);
    const next: SimulatedFailure[] = [
      ...filtered,
      {
        course_code: selectedCode,
        mode: selectedMode,
        semester: selectedMode === 'unavailable' ? currentSemester + 1 : undefined,
      },
    ];
    onChangeSimulations(next);
    onRunSimulation(next);
  };

  const removeSimulation = (code: string) => {
    const next = simulations.filter((s) => s.course_code !== code);
    onChangeSimulations(next);
    if (next.length > 0) {
      onRunSimulation(next);
    }
  };

  const triggerQuick = (code: string) => {
    const next: SimulatedFailure[] = [{ course_code: code, mode: 'fail' }];
    onChangeSimulations(next);
    onRunSimulation(next);
  };

  return (
    <div className="space-y-6">
      <header className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <h1 className="text-[28px] font-medium leading-[1.15] tracking-[-0.015em] text-[#171717]">
            What-if simulator
          </h1>
          <p className="mt-1.5 text-sm text-[#525252]">
            Simulate failing or skipping a course to trace downstream prerequisite cascades and graduation delay
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2 text-xs">
          <span className="text-[#737373]">Quick test</span>
          {QUICK_BOTTLENECKS.map((b) => (
            <button
              key={b.code}
              type="button"
              onClick={() => triggerQuick(b.code)}
              className="hairline h-8 rounded-lg bg-[#ffffff] px-2.5 font-mono text-[#525252] transition-colors duration-150 hover:bg-[#f4f4f5] hover:text-[#171717]"
              title={`Simulate failing ${b.label}`}
            >
              {b.code}
            </button>
          ))}
        </div>
      </header>

      {/* Scenario Builder Bar */}
      <section className="card-surface rounded-xl p-5">
        <div className="flex flex-wrap items-center gap-3">
          <select
            value={selectedCode}
            onChange={(e) => setSelectedCode(e.target.value)}
            aria-label="Select course to simulate"
            className="hairline h-10 min-w-[260px] flex-1 rounded-lg bg-[#fafafa] px-3 text-sm text-[#171717] focus:border-[#1d4ed8] focus:bg-[#ffffff] focus:outline-none"
          >
            {catalog.courses.map((c) => (
              <option key={c.code} value={c.code}>
                {c.code} — {c.name} (Sem {c.default_semester}, {c.downstream_count} downstream)
              </option>
            ))}
          </select>

          <div className="hairline flex rounded-lg bg-[#f4f4f5] p-0.5 text-xs">
            <button
              type="button"
              onClick={() => setSelectedMode('fail')}
              className={`h-9 rounded-[6px] px-3 transition-colors duration-150 ${
                selectedMode === 'fail'
                  ? 'bg-[#ffffff] font-medium text-[#b91c1c] shadow-[0_1px_2px_rgba(0,0,0,0.05)]'
                  : 'text-[#525252] hover:text-[#171717]'
              }`}
            >
              Fail (E)
            </button>
            <button
              type="button"
              onClick={() => setSelectedMode('skip')}
              className={`h-9 rounded-[6px] px-3 transition-colors duration-150 ${
                selectedMode === 'skip'
                  ? 'bg-[#ffffff] font-medium text-[#b45309] shadow-[0_1px_2px_rgba(0,0,0,0.05)]'
                  : 'text-[#525252] hover:text-[#171717]'
              }`}
            >
              Skip
            </button>
            <button
              type="button"
              onClick={() => setSelectedMode('unavailable')}
              className={`h-9 rounded-[6px] px-3 transition-colors duration-150 ${
                selectedMode === 'unavailable'
                  ? 'bg-[#ffffff] font-medium text-[#1e40af] shadow-[0_1px_2px_rgba(0,0,0,0.05)]'
                  : 'text-[#525252] hover:text-[#171717]'
              }`}
            >
              Unavailable
            </button>
          </div>

          <button
            type="button"
            disabled={loading}
            onClick={addSimulation}
            className="inline-flex h-10 items-center gap-2 rounded-lg bg-[#1d4ed8] px-4 text-sm font-medium text-white transition-colors duration-150 hover:bg-[#1e40af] active:scale-[0.98] disabled:opacity-60"
          >
            <Plus size={16} strokeWidth={1.5} />
            Simulate
          </button>
        </div>

        {/* IPS Credit Penalty & Currently In-Progress Courses */}
        <div className="hairline-t mt-4 flex flex-wrap items-center justify-between gap-3 pt-3 text-xs">
          <div className="flex flex-wrap items-center gap-2">
            <span className="text-[#525252]">IPS credit penalty on Sem {currentSemester + 1}</span>
            {[0, 4, 6].map((pen) => (
              <button
                key={pen}
                type="button"
                onClick={() => onChangeIpsSksPenalty(pen)}
                className={`h-7 rounded-[6px] border px-2 font-mono transition-colors duration-150 ${
                  ipsSksPenalty === pen
                    ? 'border-[#171717] bg-[#171717] text-white'
                    : 'border-[#171717]/[0.08] bg-[#fafafa] text-[#525252] hover:text-[#171717]'
                }`}
              >
                {pen === 0 ? 'None' : `-${pen} SKS / fail`}
              </button>
            ))}
          </div>

          {inProgressCodes.length > 0 && (
            <div className="flex flex-wrap items-center gap-1.5">
              <span className="text-[#737373]">Fail in-progress:</span>
              {inProgressCodes.map((code) => (
                <button
                  key={code}
                  type="button"
                  onClick={() => triggerQuick(code)}
                  className="hairline h-7 rounded-[6px] bg-[#fafafa] px-2 font-mono text-[#1e40af] hover:bg-[#f4f4f5]"
                >
                  {code}
                </button>
              ))}
            </div>
          )}
        </div>

        {simulations.length > 0 && (
          <div className="mt-4 flex flex-wrap gap-2">
            {simulations.map((sf) => {
              const c = courseByCode.get(sf.course_code);
              return (
                <div
                  key={sf.course_code}
                  className="hairline flex items-center gap-2.5 rounded-lg bg-[#fafafa] px-3 py-1.5 text-xs"
                >
                  <span
                    className="h-1.5 w-1.5 rounded-full"
                    style={{ backgroundColor: sf.mode === 'fail' ? '#b91c1c' : '#b45309' }}
                  />
                  <span className="font-mono text-[#171717]">{sf.course_code}</span>
                  <span className="text-[#525252]">{c?.name}</span>
                  <span className="font-mono capitalize text-[#737373]">({sf.mode})</span>
                  <button
                    type="button"
                    onClick={() => removeSimulation(sf.course_code)}
                    aria-label={`Remove ${sf.course_code}`}
                    className="text-[#737373] hover:text-[#171717]"
                  >
                    <X size={14} strokeWidth={1.5} />
                  </button>
                </div>
              );
            })}
          </div>
        )}
      </section>

      {loading && (
        <div className="card-surface rounded-xl p-10 text-center text-sm text-[#737373]">
          Re-solving study plan under simulated scenario
        </div>
      )}

      {!loading && result && (
        <div className="space-y-6">
          {/* 3 Compact Equal-Height Stat Cards (Numbers only) */}
          <section className="grid gap-4 md:grid-cols-3">
            <div className="card-surface rounded-xl p-5">
              <div className="text-[13px] text-[#525252]">Graduation delay</div>
              <div
                className={`mt-2 font-mono text-[28px] font-medium leading-none tabular ${
                  result.graduation_delay_semesters > 0 ? 'text-[#b91c1c]' : 'text-[#171717]'
                }`}
              >
                {result.graduation_delay_semesters > 0
                  ? `+${result.graduation_delay_semesters} sem`
                  : '0 sem'}
              </div>
              <div className="mt-2 font-mono text-xs tabular text-[#737373]">
                Sem {result.baseline_graduation_semester} baseline &rarr; Sem{' '}
                {result.revised_graduation_semester} revised
              </div>
            </div>

            <div className="card-surface rounded-xl p-5">
              <div className="text-[13px] text-[#525252]">Blocked downstream</div>
              <div
                className={`mt-2 font-mono text-[28px] font-medium leading-none tabular ${
                  result.blocked_courses.length > 0 ? 'text-[#b91c1c]' : 'text-[#171717]'
                }`}
              >
                {result.blocked_courses.length}
              </div>
              <div className="mt-2 text-xs text-[#737373]">
                Courses in transitive prerequisite closure
              </div>
            </div>

            <div className="card-surface rounded-xl p-5">
              <div className="text-[13px] text-[#525252]">Schedule shifts</div>
              <div className="mt-2 font-mono text-[28px] font-medium leading-none tabular text-[#171717]">
                {result.baseline_vs_revised_diff.length}
              </div>
              <div className="mt-2 font-mono text-xs tabular text-[#737373]">
                {result.next_semester_cap_before !== null &&
                result.next_semester_cap_after !== null &&
                result.next_semester_cap_before !== result.next_semester_cap_after
                  ? `Sem ${currentSemester + 1} cap: ${result.next_semester_cap_before} → ${result.next_semester_cap_after} SKS`
                  : `Solved in ${result.reasoning_trace.solve_time_ms} ms`}
              </div>
            </div>
          </section>

          {/* View Switcher: Changes & chains vs Revised timeline */}
          <div className="flex items-center justify-between gap-3">
            <div className="hairline inline-flex rounded-lg bg-[#f4f4f5] p-0.5 text-xs">
              <button
                type="button"
                onClick={() => setViewMode('diff')}
                className={`h-8 rounded-[6px] px-3 transition-colors duration-150 ${
                  viewMode === 'diff'
                    ? 'bg-[#ffffff] font-medium text-[#171717] shadow-[0_1px_2px_rgba(0,0,0,0.05)]'
                    : 'text-[#525252] hover:text-[#171717]'
                }`}
              >
                Changes &amp; chains
              </button>
              <button
                type="button"
                onClick={() => setViewMode('timeline')}
                className={`h-8 rounded-[6px] px-3 transition-colors duration-150 ${
                  viewMode === 'timeline'
                    ? 'bg-[#ffffff] font-medium text-[#171717] shadow-[0_1px_2px_rgba(0,0,0,0.05)]'
                    : 'text-[#525252] hover:text-[#171717]'
                }`}
              >
                Revised timeline ({result.revised_plan.length} sem)
              </button>
            </div>
          </div>

          {viewMode === 'diff' ? (
            <div className="grid items-start gap-6 lg:grid-cols-2">
            {/* Blocked Downstream Causal Chains */}
            <section className="card-surface rounded-xl p-5">
              <div className="flex items-baseline justify-between">
                <h2 className="text-base font-medium text-[#171717]">Blocked causal chains</h2>
                <span className="font-mono text-xs tabular text-[#737373]">
                  {result.blocked_courses.length} courses
                </span>
              </div>

              <div className="mt-4 divide-y divide-[#171717]/[0.06]">
                {result.blocked_courses.length === 0 ? (
                  <div className="py-8 text-center text-sm text-[#737373]">
                    No downstream prerequisite dependents for this course
                  </div>
                ) : (
                  result.blocked_courses.map((bc, idx) => (
                    <div key={idx} className="py-3 text-xs">
                      <div className="flex items-baseline justify-between gap-2">
                        <span className="text-sm font-medium text-[#171717]">
                          {bc.blocked_course_code} {bc.blocked_course_name}
                        </span>
                        <span className="font-mono tabular text-[#b91c1c]">
                          Depth {bc.chain_depth}
                        </span>
                      </div>
                      <div className="mt-1.5 font-mono text-[#737373]">
                        {bc.dependency_chain.join(' → ')}
                      </div>
                    </div>
                  ))
                )}
              </div>
            </section>

            {/* Before vs After Diff Table */}
            <section className="card-surface rounded-xl p-5">
              <div className="flex items-baseline justify-between">
                <h2 className="text-base font-medium text-[#171717]">Schedule diff</h2>
                <span className="font-mono text-xs tabular text-[#737373]">
                  {result.baseline_vs_revised_diff.length} changes
                </span>
              </div>

              <div className="mt-4 overflow-x-auto">
                {result.baseline_vs_revised_diff.length === 0 ? (
                  <div className="py-8 text-center text-sm text-[#737373]">
                    No semester placements changed vs baseline
                  </div>
                ) : (
                  <table className="w-full text-left text-xs">
                    <thead>
                      <tr className="hairline-b text-[#737373]">
                        <th className="py-2 pr-3 font-normal">Course</th>
                        <th className="py-2 pr-3 text-right font-normal">Baseline</th>
                        <th className="py-2 pr-3 text-right font-normal">Revised</th>
                        <th className="py-2 text-right font-normal">Delta</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-[#171717]/[0.06]">
                      {result.baseline_vs_revised_diff.map((d) => (
                        <tr key={d.course_code}>
                          <td className="py-2.5 pr-3">
                            <div className="font-mono text-[#171717]">{d.course_code}</div>
                            <div className="text-[#525252]">{d.course_name}</div>
                          </td>
                          <td className="py-2.5 pr-3 text-right font-mono tabular text-[#737373]">
                            {d.baseline_semester ? `S${d.baseline_semester}` : '—'}
                          </td>
                          <td className="py-2.5 pr-3 text-right font-mono tabular text-[#171717]">
                            {d.revised_semester ? `S${d.revised_semester}` : 'Dropped'}
                          </td>
                          <td className="py-2.5 text-right font-mono tabular">
                            <span
                              className={
                                d.change_type === 'delayed'
                                  ? 'text-[#b91c1c]'
                                  : d.change_type === 'retake_added'
                                    ? 'text-[#b45309]'
                                    : d.change_type === 'moved_earlier'
                                      ? 'text-[#15803d]'
                                      : 'text-[#737373]'
                              }
                            >
                              {d.change_type === 'delayed' && d.delta_semesters
                                ? `+${d.delta_semesters} sem`
                                : d.change_type === 'retake_added'
                                  ? 'Retake'
                                  : d.change_type.replace('_', ' ')}
                            </span>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                )}
              </div>
            </section>
          </div>
          ) : (
            <section className="custom-scroll overflow-x-auto pb-3">
              <div className="flex min-w-max items-start gap-4">
                {result.revised_plan.map((sem) => {
                  const pct =
                    sem.sks_cap > 0
                      ? Math.min(100, Math.round((sem.sks_used / sem.sks_cap) * 100))
                      : 0;
                  const diffMap = new Map(
                    result.baseline_vs_revised_diff.map((d) => [d.course_code, d]),
                  );
                  return (
                    <div
                      key={sem.semester}
                      className="card-surface flex w-80 shrink-0 flex-col rounded-xl p-4"
                    >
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
                      <div className="mt-3 h-[3px] w-full overflow-hidden rounded-full bg-[#171717]/[0.08]">
                        <div
                          className="h-full rounded-full"
                          style={{
                            width: `${pct}%`,
                            backgroundColor: sem.is_overflow ? '#b45309' : '#171717',
                          }}
                        />
                      </div>
                      <div className="mt-4 flex-1 space-y-2">
                        {sem.courses.length === 0 ? (
                          <div className="rounded-lg border border-dashed border-[#171717]/10 px-3 py-6 text-center text-xs text-[#737373]">
                            No courses scheduled
                          </div>
                        ) : (
                          sem.courses.map((pc) => {
                            const diff = diffMap.get(pc.code);
                            const moved = diff && diff.change_type !== 'unchanged';
                            return (
                              <div
                                key={pc.code}
                                className="hairline rounded-lg bg-[#fafafa] p-3 text-xs"
                                style={
                                  pc.is_retake
                                    ? { borderLeft: '2px solid #b91c1c' }
                                    : moved
                                      ? { borderLeft: '2px solid #b45309' }
                                      : undefined
                                }
                              >
                                <div className="flex items-center justify-between gap-2">
                                  <span className="rounded-[4px] bg-[#ffffff] px-1.5 py-0.5 font-mono text-[#525252] ring-1 ring-[#171717]/[0.08]">
                                    {pc.code}
                                  </span>
                                  <span className="font-mono tabular text-[#737373]">
                                    {pc.credits} SKS
                                  </span>
                                </div>
                                <div className="mt-1.5 text-sm font-medium text-[#171717]">
                                  {pc.name}
                                </div>
                                {moved && diff && (
                                  <div className="mt-1 font-mono text-xs text-[#b91c1c]">
                                    {diff.change_type === 'delayed' && diff.delta_semesters
                                      ? `Delayed +${diff.delta_semesters} sem (was S${diff.baseline_semester})`
                                      : diff.change_type === 'retake_added'
                                        ? 'Simulated retake'
                                        : diff.change_type.replace('_', ' ')}
                                  </div>
                                )}
                              </div>
                            );
                          })
                        )}
                      </div>
                    </div>
                  );
                })}
              </div>
            </section>
          )}
        </div>
      )}
    </div>
  );
}

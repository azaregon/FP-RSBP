import { useMemo, useState } from 'react';
import { ChevronDown, ChevronRight, ChevronUp, RotateCcw, Search } from 'lucide-react';
import {
  GRADES,
  type CatalogResponse,
  type Grade,
  type PlanOptions,
  type PlannerEngine,
  type StudentPreset,
} from '../types/api';

interface TranscriptFormProps {
  catalog: CatalogResponse;
  activePresetId: string | null;
  currentSemester: number;
  onChangeCurrentSemester: (sem: number) => void;
  transcriptMap: Record<string, Grade>;
  onSetCourseGrade: (code: string, grade: Grade | null) => void;
  onApplyPreset: (preset: StudentPreset) => void;
  onClearTranscript: () => void;
  goalMode: 'profession' | 'topic';
  onChangeGoalMode: (mode: 'profession' | 'topic') => void;
  targetProfession: string;
  onChangeTargetProfession: (id: string) => void;
  targetTopic: string;
  onChangeTargetTopic: (id: string) => void;
  semesterCaps: Record<number, number>;
  onChangeSemesterCap: (sem: number, cap: number) => void;
  onSetAllCaps: (cap: number) => void;
  defaultMaxSks: number;
  options: PlanOptions;
  onChangeOptions: (next: PlanOptions) => void;
  onGenerate: () => void;
  loading: boolean;
}

const GRADE_RANK: Record<Grade, number> = {
  A: 40,
  AB: 35,
  B: 30,
  BC: 25,
  C: 20,
  D: 10,
  E: 0,
};

function selectedGradeClass(grade: Grade, passThreshold: Grade, skillThreshold: Grade): string {
  const r = GRADE_RANK[grade];
  if (r < GRADE_RANK[passThreshold]) {
    return 'border-[#b91c1c] bg-[#b91c1c] text-white';
  }
  if (r < GRADE_RANK[skillThreshold]) {
    return 'border-[#b45309] bg-[#b45309] text-white';
  }
  return 'border-[#171717] bg-[#171717] text-white';
}

export function TranscriptForm({
  catalog,
  activePresetId,
  currentSemester,
  onChangeCurrentSemester,
  transcriptMap,
  onSetCourseGrade,
  onClearTranscript,
  goalMode,
  onChangeGoalMode,
  targetProfession,
  onChangeTargetProfession,
  targetTopic,
  onChangeTargetTopic,
  semesterCaps,
  onChangeSemesterCap,
  onSetAllCaps,
  defaultMaxSks,
  options,
  onChangeOptions,
  onGenerate,
  loading,
}: TranscriptFormProps) {
  const [search, setSearch] = useState('');
  const [categoryFilter, setCategoryFilter] = useState<'all' | 'core' | 'elective' | 'selected'>('all');
  const [policyOpen, setPolicyOpen] = useState(false);
  const [expandedUpperSems, setExpandedUpperSems] = useState<Record<number, boolean>>({});

  const stats = useMemo(() => {
    let passedSks = 0;
    let passedCount = 0;
    let weakCount = 0;
    let failedCount = 0;
    const passMin = GRADE_RANK[options.pass_threshold];
    const skillMin = GRADE_RANK[options.skill_threshold];

    for (const c of catalog.courses) {
      const g = transcriptMap[c.code];
      if (!g) continue;
      if (GRADE_RANK[g] < passMin) {
        failedCount++;
      } else {
        passedCount++;
        passedSks += c.credits;
        if (GRADE_RANK[g] < skillMin) weakCount++;
      }
    }
    return { passedSks, passedCount, weakCount, failedCount };
  }, [catalog.courses, transcriptMap, options.pass_threshold, options.skill_threshold]);

  const groupedCourses = useMemo(() => {
    const q = search.trim().toLowerCase();
    const groups = new Map<number, typeof catalog.courses>();
    for (const c of catalog.courses) {
      if (categoryFilter === 'core' && c.category !== 'core') continue;
      if (categoryFilter === 'elective' && c.category !== 'elective') continue;
      if (categoryFilter === 'selected' && !transcriptMap[c.code]) continue;
      if (q && !c.code.toLowerCase().includes(q) && !c.name.toLowerCase().includes(q)) continue;
      const arr = groups.get(c.default_semester) ?? [];
      arr.push(c);
      groups.set(c.default_semester, arr);
    }
    return Array.from(groups.entries()).sort((a, b) => a[0] - b[0]);
  }, [catalog.courses, search, categoryFilter, transcriptMap]);

  const futureSemesters = useMemo(() => {
    const list: number[] = [];
    for (let s = currentSemester + 1; s <= options.max_semester; s++) {
      list.push(s);
    }
    return list;
  }, [currentSemester, options.max_semester]);

  const activePreset = catalog.presets.find((p) => p.id === activePresetId) ?? null;
  const isSearchingOrFiltered = search.trim().length > 0 || categoryFilter !== 'all';

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <header className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <h1 className="text-[28px] font-medium leading-[1.15] tracking-[-0.015em] text-[#171717]">
            Transcript &amp; goal
            {activePreset && (
              <span className="ml-3 font-normal text-[#737373]">{activePreset.name}</span>
            )}
          </h1>
          <p className="mt-1.5 text-sm text-[#525252]">
            Mark completed or failed courses and set credit limits for upcoming semesters
          </p>
        </div>

        <div className="flex items-center gap-3">
          <button
            type="button"
            onClick={onClearTranscript}
            className="hairline inline-flex h-10 items-center gap-2 rounded-lg bg-[#ffffff] px-4 text-sm font-medium text-[#525252] transition-colors duration-150 hover:bg-[#f4f4f5] hover:text-[#171717] active:scale-[0.98]"
          >
            <RotateCcw size={16} strokeWidth={1.5} className="text-[#737373]" />
            Reset
          </button>
          <button
            type="button"
            disabled={loading}
            onClick={onGenerate}
            className="inline-flex h-10 items-center justify-center rounded-lg bg-[#1d4ed8] px-5 text-sm font-medium text-white transition-colors duration-150 hover:bg-[#1e40af] active:scale-[0.98] disabled:opacity-60"
          >
            {loading ? 'Deriving plan…' : 'Generate study plan'}
          </button>
        </div>
      </header>

      {/* Main Split Workspace — items-start prevents dead whitespace; right sidebar sticks on desktop */}
      <div className="grid items-start gap-6 xl:grid-cols-12">
        {/* Left: Full-Height Course Ledger (8 cols) */}
        <section className="card-surface rounded-xl p-5 xl:col-span-8">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div>
              <h2 className="text-base font-medium text-[#171717]">Course record</h2>
              <p className="mt-0.5 text-xs text-[#737373]">
                {options.skill_threshold} or above masters skill · {options.pass_threshold} to BC unlocks prerequisites · D or E schedules a retake
              </p>
            </div>
            <div className="flex items-center gap-4 font-mono text-xs tabular">
              <span className="text-[#171717]">
                {stats.passedCount} passed ({stats.passedSks} SKS)
              </span>
              {stats.weakCount > 0 && (
                <span className="text-[#b45309]">{stats.weakCount} weak</span>
              )}
              {stats.failedCount > 0 && (
                <span className="text-[#b91c1c]">{stats.failedCount} failed</span>
              )}
            </div>
          </div>

          {/* Search + Filter Bar */}
          <div className="mt-4 flex flex-wrap items-center gap-3">
            <div className="relative min-w-[220px] flex-1">
              <Search
                size={16}
                strokeWidth={1.5}
                className="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-[#737373]"
              />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search courses"
                className="hairline h-9 w-full rounded-lg bg-[#fafafa] pl-9 pr-3 text-sm text-[#171717] placeholder:text-[#737373] focus:border-[#1d4ed8] focus:bg-[#ffffff] focus:outline-none"
              />
            </div>

            <div className="hairline flex rounded-lg bg-[#f4f4f5] p-0.5 text-xs">
              {(['all', 'core', 'elective', 'selected'] as const).map((f) => {
                const active = categoryFilter === f;
                const label =
                  f === 'all'
                    ? 'All'
                    : f === 'core'
                      ? 'Core'
                      : f === 'elective'
                        ? 'Electives'
                        : `Marked (${Object.keys(transcriptMap).length})`;
                return (
                  <button
                    key={f}
                    type="button"
                    onClick={() => setCategoryFilter(f)}
                    className={`h-8 rounded-[6px] px-3 transition-colors duration-150 ${
                      active
                        ? 'bg-[#ffffff] font-medium text-[#171717] shadow-[0_1px_2px_rgba(0,0,0,0.05)]'
                        : 'text-[#525252] hover:text-[#171717]'
                    }`}
                  >
                    {label}
                  </button>
                );
              })}
            </div>
          </div>

          {/* Natural-Flow Semester Groups (Upper empty semesters collapse cleanly) */}
          <div className="mt-5 space-y-5">
            {groupedCourses.map(([sem, courses]) => {
              const markedInSem = courses.filter((c) => Boolean(transcriptMap[c.code])).length;
              const isUpperEmpty = sem > currentSemester && markedInSem === 0;
              const isOpen =
                isSearchingOrFiltered ||
                !isUpperEmpty ||
                Boolean(expandedUpperSems[sem]);

              return (
                <div key={sem}>
                  <button
                    type="button"
                    onClick={() =>
                      setExpandedUpperSems((prev) => ({ ...prev, [sem]: !isOpen }))
                    }
                    className="hairline-b flex w-full items-center justify-between pb-2 text-left transition-colors duration-150 hover:text-[#171717]"
                  >
                    <span className="flex items-center gap-1.5 text-xs font-medium text-[#525252]">
                      {isOpen ? (
                        <ChevronDown size={14} strokeWidth={1.5} className="text-[#737373]" />
                      ) : (
                        <ChevronRight size={14} strokeWidth={1.5} className="text-[#737373]" />
                      )}
                      Semester {sem} · {sem % 2 === 1 ? 'Ganjil' : 'Genap'}
                      {markedInSem > 0 && (
                        <span className="ml-1 font-mono text-[#171717]">({markedInSem} marked)</span>
                      )}
                    </span>
                    <span className="font-mono text-xs tabular text-[#737373]">
                      {courses.length} courses
                    </span>
                  </button>

                  {isOpen && (
                    <div className="mt-1 divide-y divide-[#171717]/[0.06]">
                      {courses.map((course) => {
                        const currentGrade = transcriptMap[course.code] ?? null;
                        return (
                          <div
                            key={course.code}
                            className="flex flex-wrap items-center justify-between gap-3 py-2.5"
                          >
                            <div className="flex min-w-[220px] flex-1 items-center gap-3">
                              <span className="rounded-[4px] bg-[#f4f4f5] px-1.5 py-0.5 font-mono text-xs tabular text-[#525252]">
                                {course.code}
                              </span>
                              <div className="min-w-0">
                                <div className="truncate text-sm font-medium text-[#171717]">
                                  {course.name}
                                </div>
                                <div className="flex items-center gap-2 text-xs text-[#737373]">
                                  <span className="font-mono tabular">{course.credits} SKS</span>
                                  <span>·</span>
                                  <span className="capitalize">{course.category}</span>
                                  {course.is_bottleneck && (
                                    <>
                                      <span>·</span>
                                      <span className="text-[#b45309]">
                                        {course.downstream_count} downstream
                                      </span>
                                    </>
                                  )}
                                </div>
                              </div>
                            </div>

                            <div className="flex items-center gap-1">
                              <button
                                type="button"
                                onClick={() => onSetCourseGrade(course.code, null)}
                                title="Not taken"
                                className={`h-7 w-7 rounded-[6px] border text-xs transition-colors duration-150 ${
                                  currentGrade === null
                                    ? 'border-[#171717]/20 bg-[#f4f4f5] font-medium text-[#171717]'
                                    : 'border-transparent text-[#737373] hover:bg-[#f4f4f5]'
                                }`}
                              >
                                —
                              </button>
                              {GRADES.map((g) => (
                                <button
                                  key={g}
                                  type="button"
                                  onClick={() =>
                                    onSetCourseGrade(course.code, currentGrade === g ? null : g)
                                  }
                                  className={`h-7 min-w-7 rounded-[6px] border px-1.5 font-mono text-xs tabular transition-colors duration-150 ${
                                    currentGrade === g
                                      ? selectedGradeClass(
                                          g,
                                          options.pass_threshold,
                                          options.skill_threshold,
                                        )
                                      : 'border-[#171717]/[0.08] bg-[#ffffff] text-[#525252] hover:border-[#171717]/25 hover:text-[#171717]'
                                  }`}
                                >
                                  {g}
                                </button>
                              ))}
                            </div>
                          </div>
                        );
                      })}
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </section>

        {/* Right: Sticky Goal, SKS Caps & Policy (4 cols) */}
        <aside className="space-y-5 xl:sticky xl:top-6 xl:col-span-4">
          {/* Standing & Target Goal */}
          <div className="card-surface rounded-xl p-5">
            <h2 className="text-base font-medium text-[#171717]">Standing &amp; target</h2>

            <div className="mt-4">
              <div className="flex items-center justify-between text-xs text-[#525252]">
                <span>Completed semester</span>
                <span className="font-mono tabular text-[#737373]">
                  Starts Sem {currentSemester + 1} ({(currentSemester + 1) % 2 === 1 ? 'Ganjil' : 'Genap'})
                </span>
              </div>
              <div className="mt-2 grid grid-cols-7 gap-1">
                {[1, 2, 3, 4, 5, 6, 7].map((s) => (
                  <button
                    key={s}
                    type="button"
                    onClick={() => onChangeCurrentSemester(s)}
                    className={`h-8 rounded-lg border font-mono text-xs tabular transition-colors duration-150 ${
                      currentSemester === s
                        ? 'border-[#171717] bg-[#171717] font-medium text-white'
                        : 'border-[#171717]/[0.08] bg-[#fafafa] text-[#525252] hover:border-[#171717]/20 hover:text-[#171717]'
                    }`}
                  >
                    S{s}
                  </button>
                ))}
              </div>
            </div>

            <div className="mt-5">
              <div className="hairline grid grid-cols-2 rounded-lg bg-[#f4f4f5] p-0.5 text-xs">
                <button
                  type="button"
                  onClick={() => onChangeGoalMode('profession')}
                  className={`h-8 rounded-[6px] transition-colors duration-150 ${
                    goalMode === 'profession'
                      ? 'bg-[#ffffff] font-medium text-[#171717] shadow-[0_1px_2px_rgba(0,0,0,0.05)]'
                      : 'text-[#525252] hover:text-[#171717]'
                  }`}
                >
                  Target profession
                </button>
                <button
                  type="button"
                  onClick={() => onChangeGoalMode('topic')}
                  className={`h-8 rounded-[6px] transition-colors duration-150 ${
                    goalMode === 'topic'
                      ? 'bg-[#ffffff] font-medium text-[#171717] shadow-[0_1px_2px_rgba(0,0,0,0.05)]'
                      : 'text-[#525252] hover:text-[#171717]'
                  }`}
                >
                  Interest topic
                </button>
              </div>

              {goalMode === 'profession' ? (
                <div className="mt-3 space-y-2">
                  {catalog.professions.map((p) => {
                    const active = targetProfession === p.id;
                    return (
                      <button
                        key={p.id}
                        type="button"
                        onClick={() => onChangeTargetProfession(p.id)}
                        className={`flex w-full items-center justify-between rounded-lg border px-3 py-2.5 text-left transition-colors duration-150 ${
                          active
                            ? 'border-[#1d4ed8] bg-[#1d4ed8]/[0.04]'
                            : 'border-[#171717]/[0.08] bg-[#ffffff] hover:border-[#171717]/20'
                        }`}
                      >
                        <div>
                          <div className="text-sm font-medium text-[#171717]">{p.name}</div>
                          <div className="mt-0.5 font-mono text-xs tabular text-[#737373]">
                            ESCO {p.esco_code} · {p.required_skills.length} skills
                          </div>
                        </div>
                        <span
                          className="h-2 w-2 rounded-full"
                          style={{ backgroundColor: active ? '#1d4ed8' : 'transparent' }}
                        />
                      </button>
                    );
                  })}
                </div>
              ) : (
                <div className="mt-3 grid grid-cols-2 gap-2">
                  {catalog.topics.map((t) => {
                    const active = targetTopic === t.id;
                    return (
                      <button
                        key={t.id}
                        type="button"
                        onClick={() => onChangeTargetTopic(t.id)}
                        className={`rounded-lg border px-3 py-2 text-left transition-colors duration-150 ${
                          active
                            ? 'border-[#1d4ed8] bg-[#1d4ed8]/[0.04]'
                            : 'border-[#171717]/[0.08] bg-[#ffffff] hover:border-[#171717]/20'
                        }`}
                      >
                        <div className="truncate text-xs font-medium text-[#171717]">{t.name}</div>
                        <div className="mt-0.5 font-mono text-xs tabular text-[#737373]">
                          {t.course_count} MK
                        </div>
                      </button>
                    );
                  })}
                </div>
              )}
            </div>
          </div>

          {/* Per-Semester Credit Caps */}
          <div className="card-surface rounded-xl p-5">
            <div className="flex items-center justify-between">
              <h2 className="text-base font-medium text-[#171717]">Credit caps</h2>
              <div className="flex items-center gap-1">
                {[18, 20, 22, 24].map((v) => (
                  <button
                    key={v}
                    type="button"
                    onClick={() => onSetAllCaps(v)}
                    className="hairline h-7 rounded-[6px] bg-[#fafafa] px-2 font-mono text-xs tabular text-[#525252] transition-colors duration-150 hover:bg-[#f4f4f5] hover:text-[#171717]"
                  >
                    {v}
                  </button>
                ))}
              </div>
            </div>

            <div className="mt-3 grid grid-cols-2 gap-2">
              {futureSemesters.map((sem) => {
                const cap = semesterCaps[sem] ?? defaultMaxSks;
                return (
                  <div
                    key={sem}
                    className="hairline flex items-center justify-between rounded-lg bg-[#fafafa] px-3 py-2"
                  >
                    <div>
                      <div className="text-xs font-medium text-[#171717]">Sem {sem}</div>
                      <div className="text-xs text-[#737373]">
                        {sem % 2 === 1 ? 'Ganjil' : 'Genap'}
                      </div>
                    </div>
                    <input
                      type="number"
                      min={6}
                      max={28}
                      aria-label={`Semester ${sem} SKS cap`}
                      value={cap}
                      onChange={(e) =>
                        onChangeSemesterCap(
                          sem,
                          Math.max(6, Math.min(28, Number(e.target.value) || 18)),
                        )
                      }
                      className="hairline h-8 w-14 rounded-[6px] bg-[#ffffff] text-center font-mono text-xs font-medium tabular text-[#171717] focus:border-[#1d4ed8] focus:outline-none"
                    />
                  </div>
                );
              })}
            </div>
          </div>

          {/* Collapsible Academic Policy */}
          <div className="card-surface rounded-xl">
            <button
              type="button"
              onClick={() => setPolicyOpen((o) => !o)}
              className="flex h-12 w-full items-center justify-between px-5 text-left"
            >
              <span className="text-sm font-medium text-[#171717]">Academic policy</span>
              <span className="flex items-center gap-2 font-mono text-xs text-[#737373]">
                <span>
                  &ge;{options.skill_threshold} · {options.planner_engine.toUpperCase()}
                </span>
                {policyOpen ? (
                  <ChevronUp size={16} strokeWidth={1.5} />
                ) : (
                  <ChevronDown size={16} strokeWidth={1.5} />
                )}
              </span>
            </button>

            {policyOpen && (
              <div className="hairline-t space-y-4 p-5 text-xs">
                <div className="grid grid-cols-2 gap-3">
                  <div>
                    <label className="block text-[#525252]">Skill threshold</label>
                    <select
                      value={options.skill_threshold}
                      onChange={(e) =>
                        onChangeOptions({ ...options, skill_threshold: e.target.value as Grade })
                      }
                      className="hairline mt-1.5 h-9 w-full rounded-lg bg-[#fafafa] px-2.5 font-mono text-xs text-[#171717]"
                    >
                      {(['A', 'AB', 'B', 'BC', 'C'] as Grade[]).map((g) => (
                        <option key={g} value={g}>
                          &ge; {g}
                        </option>
                      ))}
                    </select>
                  </div>
                  <div>
                    <label className="block text-[#525252]">Pass threshold</label>
                    <select
                      value={options.pass_threshold}
                      onChange={(e) =>
                        onChangeOptions({ ...options, pass_threshold: e.target.value as Grade })
                      }
                      className="hairline mt-1.5 h-9 w-full rounded-lg bg-[#fafafa] px-2.5 font-mono text-xs text-[#171717]"
                    >
                      {(['B', 'BC', 'C', 'D'] as Grade[]).map((g) => (
                        <option key={g} value={g}>
                          &ge; {g}
                        </option>
                      ))}
                    </select>
                  </div>
                </div>

                <div className="grid grid-cols-2 gap-3">
                  <div>
                    <label className="block text-[#525252]">Planner engine</label>
                    <select
                      value={options.planner_engine}
                      onChange={(e) =>
                        onChangeOptions({
                          ...options,
                          planner_engine: e.target.value as PlannerEngine,
                        })
                      }
                      className="hairline mt-1.5 h-9 w-full rounded-lg bg-[#fafafa] px-2.5 text-xs text-[#171717]"
                    >
                      <option value="z3">Z3 MaxSMT</option>
                      <option value="greedy">Greedy fallback</option>
                    </select>
                  </div>
                  <div>
                    <label className="block text-[#525252]">Target horizon</label>
                    <input
                      type="number"
                      min={6}
                      max={12}
                      value={options.max_semester}
                      onChange={(e) =>
                        onChangeOptions({
                          ...options,
                          max_semester: Math.max(6, Math.min(12, Number(e.target.value) || 8)),
                        })
                      }
                      className="hairline mt-1.5 h-9 w-full rounded-lg bg-[#fafafa] px-2.5 font-mono text-xs tabular text-[#171717]"
                    />
                  </div>
                </div>

                <label className="hairline flex items-center justify-between rounded-lg bg-[#fafafa] px-3 py-2.5">
                  <div>
                    <div className="text-xs font-medium text-[#171717]">Enforce Ganjil / Genap parity</div>
                    <div className="text-xs text-[#737373]">Schedule courses only in their offered term</div>
                  </div>
                  <input
                    type="checkbox"
                    checked={options.enforce_term_parity}
                    onChange={(e) =>
                      onChangeOptions({ ...options, enforce_term_parity: e.target.checked })
                    }
                    className="h-4 w-4 accent-[#1d4ed8]"
                  />
                </label>
              </div>
            )}
          </div>
        </aside>
      </div>
    </div>
  );
}

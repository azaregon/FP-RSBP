import { useMemo, useState } from 'react';
import { ChevronDown, ChevronRight, ChevronUp, Plus, RotateCcw, Search, X } from 'lucide-react';
import {
  GRADES,
  type CatalogResponse,
  type Grade,
  type GradeOrIP,
  type PlanOptions,
  type PlannerEngine,
  type Religion,
  type StudentPreset,
  type WorkloadStrategy,
} from '../types/api';

const RELIGION_OPTIONS: { value: Religion; label: string; courseCode: string }[] = [
  { value: 'islam', label: 'Agama Islam', courseCode: 'UG234901' },
  { value: 'kristen', label: 'Agama Kristen', courseCode: 'UG234902' },
  { value: 'katolik', label: 'Agama Katolik', courseCode: 'UG234903' },
  { value: 'hindu', label: 'Agama Hindu', courseCode: 'UG234904' },
  { value: 'buddha', label: 'Agama Buddha', courseCode: 'UG234905' },
  { value: 'khonghucu', label: 'Agama Khonghucu', courseCode: 'UG234906' },
];

interface TranscriptFormProps {
  catalog: CatalogResponse;
  activePresetId: string | null;
  currentSemester: number;
  onChangeCurrentSemester: (sem: number) => void;
  transcriptMap: Record<string, GradeOrIP>;
  onSetCourseGrade: (code: string, grade: GradeOrIP | null) => void;
  onApplyPreset: (preset: StudentPreset) => void;
  onClearTranscript: () => void;
  goalMode: 'profession' | 'topic';
  onChangeGoalMode: (mode: 'profession' | 'topic') => void;
  targetProfession: string;
  onChangeTargetProfession: (id: string) => void;
  targetTopic: string;
  onChangeTargetTopic: (id: string) => void;
  religion: Religion;
  onChangeReligion: (religion: Religion) => void;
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
  religion,
  onChangeReligion,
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
  const [unavailCourse, setUnavailCourse] = useState('EF234511');
  const [unavailSem, setUnavailSem] = useState(5);
  const [prefCourse, setPrefCourse] = useState('EF234601');

  const stats = useMemo(() => {
    let passedSks = 0;
    let passedCount = 0;
    let inProgressCount = 0;
    let weakCount = 0;
    let failedCount = 0;
    const passMin = GRADE_RANK[options.pass_threshold];
    const skillMin = GRADE_RANK[options.skill_threshold];

    for (const c of catalog.courses) {
      const g = transcriptMap[c.code];
      if (!g) continue;
      if (g === 'IP') {
        inProgressCount++;
        continue;
      }
      if (GRADE_RANK[g] < passMin) {
        failedCount++;
      } else {
        passedCount++;
        passedSks += c.credits;
        if (GRADE_RANK[g] < skillMin) weakCount++;
      }
    }
    return { passedSks, passedCount, inProgressCount, weakCount, failedCount };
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
              {stats.inProgressCount > 0 && (
                <span className="text-[#1e40af]">{stats.inProgressCount} IP</span>
              )}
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
                              <button
                                type="button"
                                onClick={() =>
                                  onSetCourseGrade(course.code, currentGrade === 'IP' ? null : 'IP')
                                }
                                title="Currently taking this semester (In Progress)"
                                className={`h-7 rounded-[6px] border px-1.5 font-mono text-xs transition-colors duration-150 ${
                                  currentGrade === 'IP'
                                    ? 'border-[#1d4ed8] bg-[#1d4ed8] text-white'
                                    : 'border-[#171717]/[0.08] bg-[#ffffff] text-[#525252] hover:border-[#1d4ed8]/40 hover:text-[#1e40af]'
                                }`}
                              >
                                IP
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

            <div className="mt-4 grid grid-cols-2 gap-3">
              <div>
                <div className="text-xs text-[#525252]">Completed semester</div>
                <div className="mt-1.5 grid grid-cols-7 gap-1">
                  {[1, 2, 3, 4, 5, 6, 7].map((s) => (
                    <button
                      key={s}
                      type="button"
                      onClick={() => onChangeCurrentSemester(s)}
                      className={`h-8 rounded-md border font-mono text-xs tabular transition-colors duration-150 ${
                        currentSemester === s
                          ? 'border-[#171717] bg-[#171717] font-medium text-white'
                          : 'border-[#171717]/[0.08] bg-[#fafafa] text-[#525252] hover:border-[#171717]/20 hover:text-[#171717]'
                      }`}
                    >
                      {s}
                    </button>
                  ))}
                </div>
              </div>
              <div>
                <div className="text-xs text-[#525252]">Target graduation</div>
                <div className="mt-1.5 grid grid-cols-4 gap-1">
                  {[7, 8, 9, 10].map((h) => (
                    <button
                      key={h}
                      type="button"
                      onClick={() => onChangeOptions({ ...options, max_semester: h })}
                      className={`h-8 rounded-md border font-mono text-xs tabular transition-colors duration-150 ${
                        options.max_semester === h
                          ? 'border-[#1d4ed8] bg-[#1d4ed8] font-medium text-white'
                          : 'border-[#171717]/[0.08] bg-[#fafafa] text-[#525252] hover:border-[#171717]/20 hover:text-[#171717]'
                      }`}
                    >
                      S{h}
                    </button>
                  ))}
                </div>
              </div>
            </div>

            <div className="mt-4">
              <label className="block text-xs text-[#525252]">Religion (MK Agama)</label>
              <select
                value={religion}
                onChange={(e) => onChangeReligion(e.target.value as Religion)}
                className="hairline mt-1.5 h-9 w-full rounded-lg bg-[#fafafa] px-2.5 text-xs text-[#171717]"
              >
                {RELIGION_OPTIONS.map((r) => (
                  <option key={r.value} value={r.value}>
                    {r.label} ({r.courseCode})
                  </option>
                ))}
              </select>
              <p className="mt-1.5 text-[11px] leading-snug text-[#737373]">
                Only the selected MK Agama is scheduled; the other five are mutually exclusive.
              </p>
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
                <div className="mt-3 space-y-2.5">
                  <div className="grid grid-cols-1 gap-1.5 sm:grid-cols-2 xl:grid-cols-1">
                    {catalog.professions.map((p) => {
                      const active = targetProfession === p.id;
                      return (
                        <button
                          key={p.id}
                          type="button"
                          onClick={() => onChangeTargetProfession(p.id)}
                          className={`flex w-full items-center justify-between rounded-lg border px-3 py-2 text-left transition-colors duration-150 ${
                            active
                              ? 'border-[#1d4ed8] bg-[#1d4ed8]/[0.04]'
                              : 'border-[#171717]/[0.08] bg-[#ffffff] hover:border-[#171717]/20'
                          }`}
                        >
                          <div className="min-w-0 pr-2">
                            <div className="truncate text-xs font-medium text-[#171717]">
                              {p.name}
                            </div>
                            <div className="mt-0.5 font-mono text-[11px] tabular text-[#737373]">
                              ESCO {p.esco_code} · {p.required_skills.length} skills
                            </div>
                          </div>
                          <span
                            className="h-2 w-2 shrink-0 rounded-full"
                            style={{ backgroundColor: active ? '#1d4ed8' : 'transparent' }}
                          />
                        </button>
                      );
                    })}
                  </div>

                  {/* Secondary Hybrid Profession Selector */}
                  <div className="pt-1">
                    <label className="block text-xs text-[#737373]">
                      Secondary track (optional 70/30 hybrid)
                    </label>
                    <select
                      value={options.secondary_profession ?? ''}
                      onChange={(e) =>
                        onChangeOptions({
                          ...options,
                          secondary_profession: e.target.value || null,
                        })
                      }
                      className="hairline mt-1 h-9 w-full rounded-lg bg-[#fafafa] px-2.5 text-xs text-[#171717]"
                    >
                      <option value="">None (single career focus)</option>
                      {catalog.professions
                        .filter((p) => p.id !== targetProfession)
                        .map((p) => (
                          <option key={p.id} value={p.id}>
                            + {p.name}
                          </option>
                        ))}
                    </select>
                  </div>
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
            {/* Internship / MSIB Semester Cap Preset */}
            <div className="hairline-t mt-4 pt-3">
              <div className="flex items-center justify-between text-xs">
                <span className="text-[#525252]">Internship / MSIB semester (9 SKS cap)</span>
                <div className="flex items-center gap-1">
                  {[null, 6, 7, 8].map((semVal) => {
                    const active = options.internship_semester === semVal;
                    return (
                      <button
                        key={String(semVal)}
                        type="button"
                        onClick={() =>
                          onChangeOptions({ ...options, internship_semester: semVal })
                        }
                        className={`h-7 rounded-[6px] border px-2 font-mono text-xs transition-colors duration-150 ${
                          active
                            ? 'border-[#171717] bg-[#171717] text-white'
                            : 'border-[#171717]/[0.08] bg-[#fafafa] text-[#525252] hover:text-[#171717]'
                        }`}
                      >
                        {semVal === null ? 'Off' : `S${semVal}`}
                      </button>
                    );
                  })}
                </div>
              </div>
            </div>
          </div>

          {/* Collapsible Planning Variables & Policy */}
          <div className="card-surface rounded-xl">
            <button
              type="button"
              onClick={() => setPolicyOpen((o) => !o)}
              className="flex h-12 w-full items-center justify-between px-5 text-left"
            >
              <span className="text-sm font-medium text-[#171717]">Planning variables &amp; policy</span>
              <span className="flex items-center gap-2 font-mono text-xs text-[#737373]">
                <span>
                  {options.workload_strategy.replace('_', ' ')} · &ge;{options.skill_threshold}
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
                {/* Workload Strategy & Max Heavy */}
                <div className="grid grid-cols-2 gap-3">
                  <div>
                    <label className="block text-[#525252]">Workload strategy</label>
                    <select
                      value={options.workload_strategy}
                      onChange={(e) =>
                        onChangeOptions({
                          ...options,
                          workload_strategy: e.target.value as WorkloadStrategy,
                        })
                      }
                      className="hairline mt-1.5 h-9 w-full rounded-lg bg-[#fafafa] px-2.5 text-xs text-[#171717]"
                    >
                      <option value="finish_fast">Finish fast</option>
                      <option value="balanced">Balanced SKS</option>
                      <option value="light_final_year">Light final year</option>
                    </select>
                  </div>
                  <div>
                    <label className="block text-[#525252]">Max heavy MK / sem</label>
                    <select
                      value={options.max_heavy_courses_per_sem ?? ''}
                      onChange={(e) =>
                        onChangeOptions({
                          ...options,
                          max_heavy_courses_per_sem: e.target.value ? Number(e.target.value) : null,
                        })
                      }
                      className="hairline mt-1.5 h-9 w-full rounded-lg bg-[#fafafa] px-2.5 font-mono text-xs text-[#171717]"
                    >
                      <option value="">No limit</option>
                      <option value="2">Max 2 heavy</option>
                      <option value="3">Max 3 heavy</option>
                      <option value="4">Max 4 heavy</option>
                    </select>
                  </div>
                </div>

                {/* Graduation SKS & Elective Quotas */}
                <div className="grid grid-cols-2 gap-3">
                  <div>
                    <label className="block text-[#525252]">Min total SKS</label>
                    <input
                      type="number"
                      min={0}
                      max={160}
                      placeholder="Off (e.g. 144)"
                      value={options.min_total_sks ?? ''}
                      onChange={(e) =>
                        onChangeOptions({
                          ...options,
                          min_total_sks: e.target.value ? Number(e.target.value) : null,
                        })
                      }
                      className="hairline mt-1.5 h-9 w-full rounded-lg bg-[#fafafa] px-2.5 font-mono text-xs tabular text-[#171717]"
                    />
                  </div>
                  <div>
                    <label className="block text-[#525252]">Min elective SKS</label>
                    <input
                      type="number"
                      min={0}
                      max={48}
                      placeholder="Off (e.g. 12)"
                      value={options.min_elective_sks ?? ''}
                      onChange={(e) =>
                        onChangeOptions({
                          ...options,
                          min_elective_sks: e.target.value ? Number(e.target.value) : null,
                        })
                      }
                      className="hairline mt-1.5 h-9 w-full rounded-lg bg-[#fafafa] px-2.5 font-mono text-xs tabular text-[#171717]"
                    />
                  </div>
                </div>

                {/* Unavailable Course Offerings */}
                <div>
                  <label className="block text-[#525252]">Unavailable course offerings</label>
                  <div className="mt-1.5 flex gap-1.5">
                    <select
                      value={unavailCourse}
                      onChange={(e) => setUnavailCourse(e.target.value)}
                      className="hairline h-8 min-w-0 flex-1 rounded-lg bg-[#fafafa] px-2 text-xs text-[#171717]"
                    >
                      {catalog.courses
                        .filter((c) => c.category === 'elective')
                        .map((c) => (
                          <option key={c.code} value={c.code}>
                            {c.code} {c.name}
                          </option>
                        ))}
                    </select>
                    <input
                      type="number"
                      min={1}
                      max={12}
                      value={unavailSem}
                      onChange={(e) => setUnavailSem(Number(e.target.value) || 5)}
                      className="hairline h-8 w-14 rounded-lg bg-[#fafafa] text-center font-mono text-xs tabular text-[#171717]"
                      title="Semester unavailable"
                    />
                    <button
                      type="button"
                      onClick={() => {
                        const exists = options.unavailable_offerings.some(
                          (u) => u.course_code === unavailCourse && u.semester === unavailSem,
                        );
                        if (!exists) {
                          onChangeOptions({
                            ...options,
                            unavailable_offerings: [
                              ...options.unavailable_offerings,
                              { course_code: unavailCourse, semester: unavailSem },
                            ],
                          });
                        }
                      }}
                      className="hairline flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-[#ffffff] text-[#171717] hover:bg-[#f4f4f5]"
                      title="Mark unavailable"
                    >
                      <Plus size={14} strokeWidth={1.5} />
                    </button>
                  </div>
                  {options.unavailable_offerings.length > 0 && (
                    <div className="mt-2 flex flex-wrap gap-1.5">
                      {options.unavailable_offerings.map((u) => (
                        <span
                          key={`${u.course_code}_${u.semester}`}
                          className="hairline inline-flex items-center gap-1 rounded-[4px] bg-[#fafafa] px-2 py-0.5 font-mono text-[#525252]"
                        >
                          {u.course_code} ≠ S{u.semester}
                          <button
                            type="button"
                            onClick={() =>
                              onChangeOptions({
                                ...options,
                                unavailable_offerings: options.unavailable_offerings.filter(
                                  (x) =>
                                    !(x.course_code === u.course_code && x.semester === u.semester),
                                ),
                              })
                            }
                            className="text-[#737373] hover:text-[#171717]"
                          >
                            <X size={12} strokeWidth={1.5} />
                          </button>
                        </span>
                      ))}
                    </div>
                  )}
                </div>

                {/* Pin / Avoid Electives */}
                <div>
                  <label className="block text-[#525252]">Personal elective preferences</label>
                  <div className="mt-1.5 flex gap-1.5">
                    <select
                      value={prefCourse}
                      onChange={(e) => setPrefCourse(e.target.value)}
                      className="hairline h-8 min-w-0 flex-1 rounded-lg bg-[#fafafa] px-2 text-xs text-[#171717]"
                    >
                      {catalog.courses
                        .filter((c) => c.category === 'elective')
                        .map((c) => (
                          <option key={c.code} value={c.code}>
                            {c.code} {c.name}
                          </option>
                        ))}
                    </select>
                    <button
                      type="button"
                      onClick={() => {
                        if (!options.pinned_courses.includes(prefCourse)) {
                          onChangeOptions({
                            ...options,
                            pinned_courses: [...options.pinned_courses, prefCourse],
                            excluded_courses: options.excluded_courses.filter((c) => c !== prefCourse),
                          });
                        }
                      }}
                      className="hairline h-8 rounded-lg bg-[#ffffff] px-2 font-medium text-[#1e40af] hover:bg-[#f4f4f5]"
                    >
                      Pin
                    </button>
                    <button
                      type="button"
                      onClick={() => {
                        if (!options.excluded_courses.includes(prefCourse)) {
                          onChangeOptions({
                            ...options,
                            excluded_courses: [...options.excluded_courses, prefCourse],
                            pinned_courses: options.pinned_courses.filter((c) => c !== prefCourse),
                          });
                        }
                      }}
                      className="hairline h-8 rounded-lg bg-[#ffffff] px-2 font-medium text-[#b91c1c] hover:bg-[#f4f4f5]"
                    >
                      Avoid
                    </button>
                  </div>
                  {(options.pinned_courses.length > 0 || options.excluded_courses.length > 0) && (
                    <div className="mt-2 flex flex-wrap gap-1.5">
                      {options.pinned_courses.map((c) => (
                        <span
                          key={`pin_${c}`}
                          className="hairline inline-flex items-center gap-1 rounded-[4px] bg-[#fafafa] px-2 py-0.5 font-mono text-[#1e40af]"
                        >
                          +{c}
                          <button
                            type="button"
                            onClick={() =>
                              onChangeOptions({
                                ...options,
                                pinned_courses: options.pinned_courses.filter((x) => x !== c),
                              })
                            }
                          >
                            <X size={12} strokeWidth={1.5} />
                          </button>
                        </span>
                      ))}
                      {options.excluded_courses.map((c) => (
                        <span
                          key={`ex_${c}`}
                          className="hairline inline-flex items-center gap-1 rounded-[4px] bg-[#fafafa] px-2 py-0.5 font-mono text-[#b91c1c]"
                        >
                          -{c}
                          <button
                            type="button"
                            onClick={() =>
                              onChangeOptions({
                                ...options,
                                excluded_courses: options.excluded_courses.filter((x) => x !== c),
                              })
                            }
                          >
                            <X size={12} strokeWidth={1.5} />
                          </button>
                        </span>
                      ))}
                    </div>
                  )}
                </div>

                {/* Grade Thresholds & Planner Engine */}
                <div className="hairline-t grid grid-cols-3 gap-2 pt-3">
                  <div>
                    <label className="block text-[#525252]">Skill &ge;</label>
                    <select
                      value={options.skill_threshold}
                      onChange={(e) =>
                        onChangeOptions({ ...options, skill_threshold: e.target.value as Grade })
                      }
                      className="hairline mt-1 h-8 w-full rounded-lg bg-[#fafafa] px-2 font-mono text-xs text-[#171717]"
                    >
                      {(['A', 'AB', 'B', 'BC', 'C'] as Grade[]).map((g) => (
                        <option key={g} value={g}>
                          {g}
                        </option>
                      ))}
                    </select>
                  </div>
                  <div>
                    <label className="block text-[#525252]">Pass &ge;</label>
                    <select
                      value={options.pass_threshold}
                      onChange={(e) =>
                        onChangeOptions({ ...options, pass_threshold: e.target.value as Grade })
                      }
                      className="hairline mt-1 h-8 w-full rounded-lg bg-[#fafafa] px-2 font-mono text-xs text-[#171717]"
                    >
                      {(['B', 'BC', 'C', 'D'] as Grade[]).map((g) => (
                        <option key={g} value={g}>
                          {g}
                        </option>
                      ))}
                    </select>
                  </div>
                  <div>
                    <label className="block text-[#525252]">Engine</label>
                    <select
                      value={options.planner_engine}
                      onChange={(e) =>
                        onChangeOptions({
                          ...options,
                          planner_engine: e.target.value as PlannerEngine,
                        })
                      }
                      className="hairline mt-1 h-8 w-full rounded-lg bg-[#fafafa] px-2 text-xs text-[#171717]"
                    >
                      <option value="z3">Z3</option>
                      <option value="greedy">Greedy</option>
                    </select>
                  </div>
                </div>

                <div className="space-y-2">
                  <label className="hairline flex items-center justify-between rounded-lg bg-[#fafafa] px-3 py-2">
                    <div>
                      <div className="font-medium text-[#171717]">Enforce Ganjil / Genap parity</div>
                      <div className="text-[#737373]">Schedule courses only in their offered term</div>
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

                  <label className="hairline flex items-center justify-between rounded-lg bg-[#fafafa] px-3 py-2">
                    <div>
                      <div className="font-medium text-[#171717]">Final-year co-requisite waiver</div>
                      <div className="text-[#737373]">
                        Allow concurrent prereq in final 2 sems (advisor warning)
                      </div>
                    </div>
                    <input
                      type="checkbox"
                      checked={options.allow_final_year_coreq}
                      onChange={(e) =>
                        onChangeOptions({ ...options, allow_final_year_coreq: e.target.checked })
                      }
                      className="h-4 w-4 accent-[#1d4ed8]"
                    />
                  </label>
                </div>
              </div>
            )}
          </div>
        </aside>
      </div>
    </div>
  );
}

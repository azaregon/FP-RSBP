import { useCallback, useEffect, useMemo, useState } from 'react';
import { api } from './api/client';
import { ExplanationDrawer } from './components/ExplanationDrawer';
import { Header, type ActiveTab } from './components/Header';
import { ReadinessCompare } from './components/ReadinessCompare';
import { SemesterBoard } from './components/SemesterBoard';
import { TopicExplorer } from './components/TopicExplorer';
import { TranscriptForm } from './components/TranscriptForm';
import { WhatIfSimulator } from './components/WhatIfSimulator';
import type {
  CatalogResponse,
  Grade,
  HealthResponse,
  PlanGenerateRequest,
  PlanGenerateResponse,
  PlanOptions,
  ReadinessCompareResponse,
  RemediationHint,
  SimulatedFailure,
  StudentPreset,
  TranscriptEntry,
  WhatIfResponse,
} from './types/api';

const DEFAULT_OPTIONS: PlanOptions = {
  skill_threshold: 'B',
  pass_threshold: 'C',
  enforce_term_parity: true,
  planner_engine: 'z3',
  max_semester: 8,
  retake_weak_courses: [],
};

const GRADE_RANK: Record<Grade, number> = {
  A: 40,
  AB: 35,
  B: 30,
  BC: 25,
  C: 20,
  D: 10,
  E: 0,
};

export default function App() {
  const [activeTab, setActiveTab] = useState<ActiveTab>('builder');
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [catalog, setCatalog] = useState<CatalogResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  const [activePresetId, setActivePresetId] = useState<string | null>(null);
  const [currentSemester, setCurrentSemester] = useState<number>(3);
  const [transcriptMap, setTranscriptMap] = useState<Record<string, Grade>>({});
  const [goalMode, setGoalMode] = useState<'profession' | 'topic'>('profession');
  const [targetProfession, setTargetProfession] = useState<string>('PROF_DS');
  const [targetTopic, setTargetTopic] = useState<string>('AI');
  const [semesterCaps, setSemesterCaps] = useState<Record<number, number>>({});
  const [defaultMaxSks, setDefaultMaxSks] = useState<number>(24);
  const [options, setOptions] = useState<PlanOptions>(DEFAULT_OPTIONS);

  const [plan, setPlan] = useState<PlanGenerateResponse | null>(null);
  const [planDirty, setPlanDirty] = useState(false);
  const [planLoading, setPlanLoading] = useState(false);

  const [readiness, setReadiness] = useState<ReadinessCompareResponse | null>(null);
  const [readinessLoading, setReadinessLoading] = useState(false);

  const [whatIfSims, setWhatIfSims] = useState<SimulatedFailure[]>([
    { course_code: 'EF234303', mode: 'fail' },
  ]);
  const [whatIfResult, setWhatIfResult] = useState<WhatIfResponse | null>(null);
  const [whatIfLoading, setWhatIfLoading] = useState(false);

  const [drawerCourse, setDrawerCourse] = useState<string | null>(null);
  const [drawerProfessionOverride, setDrawerProfessionOverride] = useState<string | null>(null);

  const transcriptEntries: TranscriptEntry[] = useMemo(
    () =>
      Object.entries(transcriptMap).map(([course_code, grade]) => ({
        course_code,
        grade,
      })),
    [transcriptMap],
  );

  const failedCount = useMemo(() => {
    const passMin = GRADE_RANK[options.pass_threshold];
    return Object.values(transcriptMap).filter((g) => GRADE_RANK[g] < passMin).length;
  }, [transcriptMap, options.pass_threshold]);

  useEffect(() => {
    Promise.all([api.getHealth(), api.getCatalog()])
      .then(([h, cat]) => {
        setHealth(h);
        setCatalog(cat);
        const rani = cat.presets.find((p) => p.id === 'STU_RANI') ?? cat.presets[0];
        if (rani) {
          const map: Record<string, Grade> = {};
          for (const t of rani.transcript) map[t.course_code] = t.grade;
          setActivePresetId(rani.id);
          setTranscriptMap(map);
          setCurrentSemester(rani.current_semester);
          setDefaultMaxSks(rani.max_credits);
          setTargetProfession(rani.suggested_profession);
        }
      })
      .catch((err) => setError(`Could not reach Study Path Planner API: ${err.message}`));
  }, []);

  const buildPlanRequest = useCallback(
    (overrides?: Partial<PlanGenerateRequest>): PlanGenerateRequest => ({
      current_semester: overrides?.current_semester ?? currentSemester,
      transcript: overrides?.transcript ?? transcriptEntries,
      target_profession:
        overrides?.target_profession !== undefined
          ? overrides.target_profession
          : goalMode === 'profession'
            ? targetProfession
            : null,
      target_topic:
        overrides?.target_topic !== undefined
          ? overrides.target_topic
          : goalMode === 'topic'
            ? targetTopic
            : null,
      semester_sks_caps: overrides?.semester_sks_caps ?? semesterCaps,
      default_max_sks: overrides?.default_max_sks ?? defaultMaxSks,
      options: overrides?.options ?? options,
    }),
    [
      currentSemester,
      transcriptEntries,
      goalMode,
      targetProfession,
      targetTopic,
      semesterCaps,
      defaultMaxSks,
      options,
    ],
  );

  const runGeneratePlan = useCallback(
    async (overrides?: Partial<PlanGenerateRequest>, navigate = true) => {
      setPlanLoading(true);
      setError(null);
      try {
        const req = buildPlanRequest(overrides);
        const res = await api.generatePlan(req);
        setPlan(res);
        setPlanDirty(false);
        if (navigate) setActiveTab('plan');
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to generate study plan');
      } finally {
        setPlanLoading(false);
      }
    },
    [buildPlanRequest],
  );

  const runCompareReadiness = useCallback(async () => {
    setReadinessLoading(true);
    setError(null);
    try {
      const res = await api.compareReadiness({
        transcript: transcriptEntries,
        current_semester: currentSemester,
        skill_threshold: options.skill_threshold,
        pass_threshold: options.pass_threshold,
      });
      setReadiness(res);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to compare readiness');
    } finally {
      setReadinessLoading(false);
    }
  }, [transcriptEntries, currentSemester, options.skill_threshold, options.pass_threshold]);

  const runWhatIf = useCallback(
    async (overrideSims?: SimulatedFailure[]) => {
      const sims = overrideSims ?? whatIfSims;
      if (sims.length === 0) return;
      setWhatIfLoading(true);
      setError(null);
      try {
        const req = {
          ...buildPlanRequest(),
          simulated_failures: sims,
        };
        const res = await api.simulateWhatIf(req);
        setWhatIfResult(res);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to run what-if simulation');
      } finally {
        setWhatIfLoading(false);
      }
    },
    [buildPlanRequest, whatIfSims],
  );

  useEffect(() => {
    if (activeTab === 'readiness' && catalog) {
      runCompareReadiness();
    }
  }, [activeTab, catalog, runCompareReadiness]);

  useEffect(() => {
    if (activeTab === 'whatif' && catalog && !whatIfResult && whatIfSims.length > 0) {
      runWhatIf();
    }
  }, [activeTab, catalog, whatIfResult, whatIfSims, runWhatIf]);

  const handleApplyPreset = (preset: StudentPreset) => {
    const map: Record<string, Grade> = {};
    for (const t of preset.transcript) map[t.course_code] = t.grade;
    setActivePresetId(preset.id);
    setTranscriptMap(map);
    setCurrentSemester(preset.current_semester);
    setDefaultMaxSks(preset.max_credits);
    setSemesterCaps({});
    setGoalMode('profession');
    setTargetProfession(preset.suggested_profession);
    setOptions({ ...DEFAULT_OPTIONS });
    setWhatIfResult(null);
    if (plan) setPlanDirty(true);
    if (activeTab === 'plan') {
      runGeneratePlan(
        {
          current_semester: preset.current_semester,
          transcript: preset.transcript,
          target_profession: preset.suggested_profession,
          target_topic: null,
          semester_sks_caps: {},
          default_max_sks: preset.max_credits,
          options: DEFAULT_OPTIONS,
        },
        false,
      );
    }
  };

  const handleApplyRemediation = (hint: RemediationHint) => {
    if (hint.action_type === 'extend_horizon') {
      const nextMax = Number(hint.params.max_semester) || options.max_semester + 2;
      const nextOpts = { ...options, max_semester: nextMax };
      setOptions(nextOpts);
      runGeneratePlan({ options: nextOpts }, false);
    } else if (hint.action_type === 'disable_term_parity') {
      const nextOpts = { ...options, enforce_term_parity: false };
      setOptions(nextOpts);
      runGeneratePlan({ options: nextOpts }, false);
    } else if (hint.action_type === 'raise_sks_cap') {
      const rawCaps = (hint.params.semester_sks_caps ?? {}) as Record<string, number>;
      const nextCaps = { ...semesterCaps };
      for (const [k, v] of Object.entries(rawCaps)) {
        nextCaps[Number(k)] = Number(v);
      }
      setSemesterCaps(nextCaps);
      runGeneratePlan({ semester_sks_caps: nextCaps }, false);
    }
  };

  const handleToggleWeakRetake = (courseCode: string) => {
    const exists = options.retake_weak_courses.includes(courseCode);
    const nextList = exists
      ? options.retake_weak_courses.filter((c) => c !== courseCode)
      : [...options.retake_weak_courses, courseCode];
    const nextOpts = { ...options, retake_weak_courses: nextList };
    setOptions(nextOpts);
    runGeneratePlan({ options: nextOpts }, false);
  };

  const handleQuickWhatIf = (courseCode: string, mode: 'fail' | 'skip') => {
    const nextSims: SimulatedFailure[] = [{ course_code: courseCode, mode }];
    setWhatIfSims(nextSims);
    setActiveTab('whatif');
    runWhatIf(nextSims);
  };

  const handleSelectCareerAndPlan = (professionId: string) => {
    setGoalMode('profession');
    setTargetProfession(professionId);
    runGeneratePlan({ target_profession: professionId, target_topic: null }, true);
  };

  return (
    <div className="min-h-screen bg-[#fafafa] text-[#171717]">
      <Header
        activeTab={activeTab}
        onSelectTab={setActiveTab}
        health={health}
        hasPlan={plan !== null}
        presets={catalog?.presets ?? []}
        activePresetId={activePresetId}
        onSelectPreset={handleApplyPreset}
        takenCount={transcriptEntries.length}
        failedCount={failedCount}
      />

      <main className="lg:pl-64">
        <div className="mx-auto max-w-[1440px] px-6 py-8 lg:px-8">
          {error && (
            <div className="mb-6 rounded-xl border border-[#b91c1c]/20 bg-[#ffffff] px-4 py-3 text-sm text-[#b91c1c]">
              {error}
            </div>
          )}

          {!catalog ? (
            <div className="card-surface rounded-xl p-12 text-center text-sm text-[#737373]">
              Loading ITS Informatics curriculum graph
            </div>
          ) : (
            <div key={activeTab} className="view-enter">
              {activeTab === 'builder' && (
                <TranscriptForm
                  catalog={catalog}
                  activePresetId={activePresetId}
                  currentSemester={currentSemester}
                  onChangeCurrentSemester={(s) => {
                    setCurrentSemester(s);
                    if (plan) setPlanDirty(true);
                  }}
                  transcriptMap={transcriptMap}
                  onSetCourseGrade={(code, grade) => {
                    setActivePresetId(null);
                    if (plan) setPlanDirty(true);
                    setTranscriptMap((prev) => {
                      const next = { ...prev };
                      if (grade === null) delete next[code];
                      else next[code] = grade;
                      return next;
                    });
                  }}
                  onApplyPreset={handleApplyPreset}
                  onClearTranscript={() => {
                    setActivePresetId(null);
                    setTranscriptMap({});
                    setPlan(null);
                    setPlanDirty(false);
                    setWhatIfResult(null);
                  }}
                  goalMode={goalMode}
                  onChangeGoalMode={(m) => {
                    setGoalMode(m);
                    if (plan) setPlanDirty(true);
                  }}
                  targetProfession={targetProfession}
                  onChangeTargetProfession={(id) => {
                    setTargetProfession(id);
                    if (plan) setPlanDirty(true);
                  }}
                  targetTopic={targetTopic}
                  onChangeTargetTopic={(id) => {
                    setTargetTopic(id);
                    if (plan) setPlanDirty(true);
                  }}
                  semesterCaps={semesterCaps}
                  onChangeSemesterCap={(sem, cap) => {
                    setSemesterCaps((prev) => ({ ...prev, [sem]: cap }));
                    if (plan) setPlanDirty(true);
                  }}
                  onSetAllCaps={(cap) => {
                    setDefaultMaxSks(cap);
                    const next: Record<number, number> = {};
                    for (let s = currentSemester + 1; s <= options.max_semester; s++) {
                      next[s] = cap;
                    }
                    setSemesterCaps(next);
                    if (plan) setPlanDirty(true);
                  }}
                  defaultMaxSks={defaultMaxSks}
                  options={options}
                  onChangeOptions={(nextOpts) => {
                    setOptions(nextOpts);
                    if (plan) setPlanDirty(true);
                  }}
                  onGenerate={() => runGeneratePlan()}
                  loading={planLoading}
                />
              )}

              {activeTab === 'plan' && (
                <SemesterBoard
                  plan={plan}
                  planDirty={planDirty}
                  loading={planLoading}
                  onRegenerate={() => runGeneratePlan(undefined, false)}
                  onInspectCourse={(code) => {
                    setDrawerProfessionOverride(null);
                    setDrawerCourse(code);
                  }}
                  onQuickWhatIf={handleQuickWhatIf}
                  onApplyRemediation={handleApplyRemediation}
                  retakeWeakCourses={options.retake_weak_courses}
                  onToggleWeakRetake={handleToggleWeakRetake}
                  onBackToBuilder={() => setActiveTab('builder')}
                />
              )}

              {activeTab === 'readiness' && (
                <ReadinessCompare
                  data={readiness}
                  loading={readinessLoading}
                  onSelectCareerAndPlan={handleSelectCareerAndPlan}
                  onInspectCourse={(code, profId) => {
                    setDrawerProfessionOverride(profId);
                    setDrawerCourse(code);
                  }}
                />
              )}

              {activeTab === 'whatif' && (
                <WhatIfSimulator
                  catalog={catalog}
                  simulations={whatIfSims}
                  onChangeSimulations={setWhatIfSims}
                  result={whatIfResult}
                  loading={whatIfLoading}
                  onRunSimulation={runWhatIf}
                />
              )}

              {activeTab === 'topics' && (
                <TopicExplorer
                  catalog={catalog}
                  transcript={transcriptEntries}
                  skillThreshold={options.skill_threshold}
                  passThreshold={options.pass_threshold}
                  onInspectCourse={(code) => {
                    setDrawerProfessionOverride(null);
                    setDrawerCourse(code);
                  }}
                />
              )}
            </div>
          )}
        </div>
      </main>

      <ExplanationDrawer
        courseCode={drawerCourse}
        professionId={
          drawerProfessionOverride ??
          (goalMode === 'profession' ? targetProfession : null)
        }
        explanation={drawerCourse && plan ? (plan.explanations[drawerCourse] ?? null) : null}
        reasoningTrace={plan?.reasoning_trace ?? null}
        onClose={() => {
          setDrawerCourse(null);
          setDrawerProfessionOverride(null);
        }}
      />
    </div>
  );
}

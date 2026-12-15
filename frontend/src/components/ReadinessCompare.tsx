import { useState } from 'react';
import { ArrowRight, ChevronDown, ChevronRight } from 'lucide-react';
import type { ReadinessCompareResponse } from '../types/api';

interface ReadinessCompareProps {
  data: ReadinessCompareResponse | null;
  loading: boolean;
  onSelectCareerAndPlan: (professionId: string) => void;
  onInspectCourse: (courseCode: string, professionId: string) => void;
}

export function ReadinessCompare({
  data,
  loading,
  onSelectCareerAndPlan,
  onInspectCourse,
}: ReadinessCompareProps) {
  const [e2Open, setE2Open] = useState(false);
  if (loading && !data) {
    return (
      <div className="card-surface rounded-xl p-12 text-center text-sm text-[#737373]">
        Computing skill readiness across all career tracks
      </div>
    );
  }

  if (!data) {
    return (
      <div className="card-surface rounded-xl p-12 text-center text-sm text-[#737373]">
        Mark completed courses in Transcript to compare readiness across career tracks
      </div>
    );
  }

  const bestReadiness = Math.max(...data.professions.map((p) => p.readiness_pct));

  return (
    <div className="space-y-6">
      <header>
        <h1 className="text-[28px] font-medium leading-[1.15] tracking-[-0.015em] text-[#171717]">
          Career readiness
        </h1>
        <p className="mt-1.5 text-sm text-[#525252]">
          Weighted skill coverage across Informatics career tracks and differentiating elective recommendations
        </p>
      </header>

      {/* Career Readiness Grid (8 Informatics Tracks) */}
      <section className="grid gap-4 md:grid-cols-2 2xl:grid-cols-4">
        {data.professions.map((card) => {
          const isLeader = card.readiness_pct === bestReadiness && bestReadiness > 0;
          return (
            <div
              key={card.profession_id}
              className="card-surface flex flex-col justify-between rounded-xl p-5"
            >
              <div>
                <div className="flex items-start justify-between gap-3">
                  <div>
                    <div className="font-mono text-xs text-[#737373]">ESCO {card.esco_code}</div>
                    <h2 className="mt-1 text-base font-medium text-[#171717]">
                      {card.profession_name}
                    </h2>
                  </div>
                  <div className="text-right">
                    <div
                      className={`font-mono text-[28px] font-medium leading-none tabular ${
                        isLeader ? 'text-[#1d4ed8]' : 'text-[#171717]'
                      }`}
                    >
                      {card.readiness_pct}%
                    </div>
                    <div className="mt-1 text-xs text-[#737373]">Weighted</div>
                  </div>
                </div>

                {/* Comparison Bar */}
                <div className="mt-4">
                  <div className="h-1.5 w-full overflow-hidden rounded-full bg-[#171717]/[0.08]">
                    <div
                      className="h-full rounded-full"
                      style={{
                        width: `${Math.min(100, card.readiness_pct)}%`,
                        backgroundColor: isLeader ? '#1d4ed8' : '#525252',
                      }}
                    />
                  </div>
                  <div className="mt-2 flex items-center justify-between font-mono text-xs tabular text-[#737373]">
                    <span>Essential {card.essential_covered_pct}%</span>
                    <span>
                      {card.mastered_skills.length} mastered · {card.missing_skills.length} missing
                    </span>
                  </div>
                </div>

                {/* Skill Breakdown List */}
                <div className="hairline-t mt-5 pt-4">
                  <div className="text-xs font-medium text-[#525252]">Required skills</div>
                  <div className="mt-2 space-y-1.5 text-xs">
                    {card.mastered_skills.map((s) => (
                      <div key={s.skill_id} className="flex items-center justify-between gap-2">
                        <span className="flex items-center gap-2 text-[#171717]">
                          <span className="h-1.5 w-1.5 rounded-full bg-[#15803d]" />
                          {s.display_name}
                        </span>
                        <span className="font-mono tabular text-[#15803d]">{s.grade}</span>
                      </div>
                    ))}
                    {card.weak_skills.map((s) => (
                      <div key={s.skill_id} className="flex items-center justify-between gap-2">
                        <span className="flex items-center gap-2 text-[#171717]">
                          <span className="h-1.5 w-1.5 rounded-full bg-[#b45309]" />
                          {s.display_name}
                        </span>
                        <span className="font-mono tabular text-[#b45309]">{s.grade}</span>
                      </div>
                    ))}
                    {card.missing_skills.map((s) => (
                      <div key={s.skill_id} className="flex items-center justify-between gap-2">
                        <span className="flex items-center gap-2 text-[#737373]">
                          <span className="h-1.5 w-1.5 rounded-full bg-[#d4d4d8]" />
                          {s.display_name}
                        </span>
                        <span className="font-mono text-[#737373]">Gap</span>
                      </div>
                    ))}
                  </div>
                </div>

                {/* Differentiating Electives */}
                <div className="hairline-t mt-5 pt-4">
                  <div className="text-xs font-medium text-[#525252]">Recommended electives</div>
                  <div className="mt-2 space-y-1.5">
                    {card.recommended_electives.map((el) => (
                      <button
                        key={el.code}
                        type="button"
                        onClick={() => onInspectCourse(el.code, card.profession_id)}
                        className="hairline flex w-full items-center justify-between gap-2 rounded-lg bg-[#fafafa] px-3 py-2 text-left text-xs transition-colors duration-150 hover:border-[#171717]/20 hover:bg-[#ffffff]"
                      >
                        <span className="flex min-w-0 items-center gap-2">
                          <span className="font-mono text-[#525252]">{el.code}</span>
                          <span className="truncate font-medium text-[#171717]">{el.name}</span>
                        </span>
                        {card.unique_electives.includes(el.code) && (
                          <span className="shrink-0 font-mono text-[#1e40af]">Unique</span>
                        )}
                      </button>
                    ))}
                  </div>
                </div>
              </div>

              <button
                type="button"
                onClick={() => onSelectCareerAndPlan(card.profession_id)}
                className={`mt-5 inline-flex min-h-10 w-full items-center justify-center gap-2 rounded-lg px-4 py-2 text-sm font-medium transition-colors duration-150 active:scale-[0.98] ${
                  isLeader
                    ? 'bg-[#1d4ed8] text-white hover:bg-[#1e40af]'
                    : 'hairline bg-[#ffffff] text-[#171717] hover:bg-[#f4f4f5]'
                }`}
              >
                Plan this track
                <ArrowRight size={16} strokeWidth={1.5} />
              </button>
            </div>
          );
        })}
      </section>

      {/* Collapsible Evaluation Metric: Pairwise Elective Differentiation (E2) */}
      <section className="card-surface rounded-xl">
        <button
          type="button"
          onClick={() => setE2Open((o) => !o)}
          className="flex h-12 w-full items-center justify-between px-5 text-left"
        >
          <span className="flex items-center gap-2 text-sm font-medium text-[#171717]">
            {e2Open ? (
              <ChevronDown size={16} strokeWidth={1.5} className="text-[#737373]" />
            ) : (
              <ChevronRight size={16} strokeWidth={1.5} className="text-[#737373]" />
            )}
            Pairwise elective differentiation (E2 evaluation metric)
          </span>
          <span className="font-mono text-xs tabular text-[#15803d]">
            {data.pairwise_course_diff_matrix.filter((r) => r.meets_target).length}/
            {data.pairwise_course_diff_matrix.length} pairs pass · Min diff{' '}
            {Math.min(...data.pairwise_course_diff_matrix.map((r) => r.symmetric_diff_count))} (&ge; 3)
          </span>
        </button>

        {e2Open && (
          <div className="hairline-t overflow-x-auto px-5 py-4">
            <table className="w-full text-left text-xs">
              <thead>
                <tr className="hairline-b text-[#737373]">
                  <th className="py-2.5 pr-4 font-normal">Profession pair</th>
                  <th className="py-2.5 pr-4 font-normal">Unique to track A</th>
                  <th className="py-2.5 pr-4 font-normal">Unique to track B</th>
                  <th className="py-2.5 pr-4 text-right font-normal">Symmetric diff</th>
                  <th className="py-2.5 text-right font-normal">Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[#171717]/[0.06]">
                {data.pairwise_course_diff_matrix.map((row) => (
                  <tr key={`${row.profession_a_id}_${row.profession_b_id}`}>
                    <td className="py-3 pr-4 text-sm font-medium text-[#171717]">
                      {row.profession_a_name} vs {row.profession_b_name}
                    </td>
                    <td className="py-3 pr-4 font-mono text-[#525252]">
                      {row.only_in_a.join(', ') || '—'}
                    </td>
                    <td className="py-3 pr-4 font-mono text-[#525252]">
                      {row.only_in_b.join(', ') || '—'}
                    </td>
                    <td className="py-3 pr-4 text-right font-mono text-sm font-medium tabular text-[#171717]">
                      {row.symmetric_diff_count}
                    </td>
                    <td className="py-3 text-right font-mono">
                      <span className={row.meets_target ? 'text-[#15803d]' : 'text-[#b91c1c]'}>
                        {row.meets_target ? 'Pass' : 'Below target'}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  );
}

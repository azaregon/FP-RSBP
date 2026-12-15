import { useEffect, useState } from 'react';
import { ExternalLink } from 'lucide-react';
import { api } from '../api/client';
import type {
  CatalogResponse,
  Grade,
  TopicExploreResponse,
  TranscriptEntry,
} from '../types/api';

interface TopicExplorerProps {
  catalog: CatalogResponse;
  transcript: TranscriptEntry[];
  skillThreshold: Grade;
  passThreshold: Grade;
  onInspectCourse: (courseCode: string) => void;
}

const DOT_COLOR: Record<string, string> = {
  passed: '#15803d',
  mastered: '#15803d',
  weak: '#b45309',
  failed: '#b91c1c',
  missing: '#d4d4d8',
  eligible: '#1d4ed8',
  locked: '#a3a3a3',
  unassessed: '#a3a3a3',
};

export function TopicExplorer({
  catalog,
  transcript,
  skillThreshold,
  passThreshold,
  onInspectCourse,
}: TopicExplorerProps) {
  const [selectedTopicId, setSelectedTopicId] = useState<string>(catalog.topics[0]?.id ?? 'ICV');
  const [data, setData] = useState<TopicExploreResponse | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    let active = true;
    setLoading(true);
    api
      .exploreTopic(selectedTopicId, transcript, skillThreshold, passThreshold)
      .then((res) => {
        if (active) setData(res);
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [selectedTopicId, transcript, skillThreshold, passThreshold]);

  return (
    <div className="space-y-6">
      <header>
        <h1 className="text-[28px] font-medium leading-[1.15] tracking-[-0.015em] text-[#171717]">
          Topics
        </h1>
        <p className="mt-1.5 text-sm text-[#525252]">
          Browse Informatics knowledge areas, linked ESCO skills, and prerequisite depth
        </p>
      </header>

      <div className="grid items-start gap-6 lg:grid-cols-12">
        {/* Left Topic Index */}
        <aside className="card-surface rounded-xl p-4 lg:sticky lg:top-6 lg:col-span-4">
          <div className="mb-2 px-2 text-xs text-[#737373]">Knowledge areas</div>
          <div className="space-y-1">
            {catalog.topics.map((t) => {
              const active = selectedTopicId === t.id;
              return (
                <button
                  key={t.id}
                  type="button"
                  onClick={() => setSelectedTopicId(t.id)}
                  className={`flex h-10 w-full items-center justify-between rounded-lg px-3 text-left text-sm transition-colors duration-150 ${
                    active
                      ? 'bg-[#f4f4f5] font-medium text-[#171717]'
                      : 'text-[#525252] hover:bg-[#fafafa] hover:text-[#171717]'
                  }`}
                >
                  <span className="truncate">{t.name}</span>
                  <span className="font-mono text-xs tabular text-[#737373]">
                    {t.course_count} MK
                  </span>
                </button>
              );
            })}
          </div>
        </aside>

        {/* Right Detail Column */}
        <section className="space-y-5 lg:col-span-8">
          {loading && !data ? (
            <div className="card-surface rounded-xl p-10 text-center text-sm text-[#737373]">
              Loading topic graph
            </div>
          ) : data ? (
            <>
              {/* Skills */}
              <div className="card-surface rounded-xl p-5">
                <div className="flex items-baseline justify-between gap-2">
                  <h2 className="text-base font-medium text-[#171717]">{data.topic.name}</h2>
                  <span className="font-mono text-xs tabular text-[#737373]">
                    {data.skills.length} skills · {data.courses.length} courses
                  </span>
                </div>

                {data.skills.length > 0 && (
                  <div className="mt-4 grid gap-3 sm:grid-cols-2">
                    {data.skills.map((s) => (
                      <div
                        key={s.id}
                        className="hairline rounded-lg bg-[#fafafa] p-3 text-xs"
                      >
                        <div className="flex items-center justify-between gap-2">
                          <span className="flex items-center gap-2 font-medium text-[#171717]">
                            <span
                              className="h-1.5 w-1.5 rounded-full"
                              style={{ backgroundColor: DOT_COLOR[s.status] ?? '#a3a3a3' }}
                            />
                            {s.display_name}
                          </span>
                          <span className="font-mono capitalize text-[#737373]">{s.status}</span>
                        </div>
                        <div className="mt-1.5 flex items-center justify-between gap-2 text-[#737373]">
                          <span className="truncate">
                            {s.professions.join(', ') || 'General Informatics'}
                          </span>
                          {s.esco_uri && (
                            <a
                              href={s.esco_uri}
                              target="_blank"
                              rel="noreferrer"
                              className="inline-flex shrink-0 items-center gap-1 text-[#1e40af] hover:underline"
                            >
                              ESCO
                              <ExternalLink size={12} strokeWidth={1.5} />
                            </a>
                          )}
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>

              {/* Courses Table */}
              <div className="card-surface rounded-xl p-5">
                <h3 className="text-base font-medium text-[#171717]">Courses</h3>
                <div className="mt-3 overflow-x-auto">
                  <table className="w-full text-left text-xs">
                    <thead>
                      <tr className="hairline-b text-[#737373]">
                        <th className="py-2 pr-3 font-normal">Course</th>
                        <th className="py-2 pr-3 text-right font-normal">Sem</th>
                        <th className="py-2 pr-3 text-right font-normal">Depth</th>
                        <th className="py-2 pr-3 text-right font-normal">Status</th>
                        <th className="py-2 text-right font-normal">Graph</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-[#171717]/[0.06]">
                      {data.courses.map((c) => (
                        <tr key={c.code}>
                          <td className="py-2.5 pr-3">
                            <div className="flex items-center gap-2">
                              <span className="rounded-[4px] bg-[#f4f4f5] px-1.5 py-0.5 font-mono text-[#525252]">
                                {c.code}
                              </span>
                              <span className="text-sm font-medium text-[#171717]">{c.name}</span>
                            </div>
                            {c.teaches_skills.length > 0 && (
                              <div className="mt-1 text-[#737373]">
                                Teaches {c.teaches_skills.join(', ')}
                              </div>
                            )}
                          </td>
                          <td className="py-2.5 pr-3 text-right font-mono tabular text-[#525252]">
                            S{c.default_semester} · {c.credits} SKS
                          </td>
                          <td className="py-2.5 pr-3 text-right font-mono tabular text-[#737373]">
                            {c.prerequisite_depth}
                          </td>
                          <td className="py-2.5 pr-3 text-right font-mono capitalize">
                            <span style={{ color: DOT_COLOR[c.student_status] ?? '#525252' }}>
                              {c.student_status}
                            </span>
                          </td>
                          <td className="py-2.5 text-right">
                            <button
                              type="button"
                              onClick={() => onInspectCourse(c.code)}
                              className="font-medium text-[#1e40af] hover:text-[#171717]"
                            >
                              Inspect
                            </button>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            </>
          ) : null}
        </section>
      </div>
    </div>
  );
}

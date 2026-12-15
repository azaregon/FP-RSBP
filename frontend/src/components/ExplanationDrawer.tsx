import { useEffect, useMemo, useState } from 'react';
import {
  Background,
  Controls,
  MarkerType,
  ReactFlow,
  type Edge,
  type Node,
} from '@xyflow/react';
import { X } from 'lucide-react';
import { api } from '../api/client';
import type {
  CourseExplanation,
  CourseGraphResponse,
  GraphEdge,
  ReasoningTrace,
} from '../types/api';

interface ExplanationDrawerProps {
  courseCode: string | null;
  professionId: string | null;
  explanation: CourseExplanation | null;
  reasoningTrace: ReasoningTrace | null;
  onClose: () => void;
}

const NODE_STYLES: Record<string, { bg: string; border: string; text: string }> = {
  prereq: { bg: '#ffffff', border: '#d4d4d8', text: '#525252' },
  target_course: { bg: '#171717', border: '#171717', text: '#ffffff' },
  course: { bg: '#ffffff', border: '#a3a3a3', text: '#171717' },
  skill: { bg: '#ffffff', border: '#15803d', text: '#171717' },
  profession: { bg: '#ffffff', border: '#1d4ed8', text: '#1e40af' },
  topic: { bg: '#ffffff', border: '#737373', text: '#171717' },
};

export function ExplanationDrawer({
  courseCode,
  professionId,
  explanation,
  reasoningTrace,
  onClose,
}: ExplanationDrawerProps) {
  const [tab, setTab] = useState<'graph' | 'trace'>('graph');
  const [graphData, setGraphData] = useState<CourseGraphResponse | null>(null);
  const [selectedEdge, setSelectedEdge] = useState<GraphEdge | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!courseCode) return;
    let active = true;
    setLoading(true);
    setSelectedEdge(null);
    api
      .getCourseGraph(courseCode, professionId)
      .then((res) => {
        if (active) setGraphData(res);
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [courseCode, professionId]);

  const { flowNodes, flowEdges } = useMemo(() => {
    if (!graphData) return { flowNodes: [] as Node[], flowEdges: [] as Edge[] };

    const tierOrder: Record<string, number> = {
      prereq: 0,
      target_course: 1,
      course: 1,
      skill: 2,
      topic: 2,
      profession: 3,
    };

    const byTier = new Map<number, typeof graphData.nodes>();
    for (const n of graphData.nodes) {
      const t = tierOrder[n.node_type] ?? 1;
      const list = byTier.get(t) ?? [];
      list.push(n);
      byTier.set(t, list);
    }

    const nodes: Node[] = [];
    for (const [tier, list] of byTier.entries()) {
      list.forEach((n, idx) => {
        const style = NODE_STYLES[n.node_type] ?? NODE_STYLES.course;
        nodes.push({
          id: n.id,
          position: { x: tier * 368 + 24, y: idx * 108 + 28 },
          data: { label: n.label },
          style: {
            background: style.bg,
            border: `1.5px solid ${style.border}`,
            color: style.text,
            borderRadius: 10,
            fontSize: 12,
            fontWeight: 500,
            fontFamily: 'IBM Plex Sans, system-ui, sans-serif',
            padding: '10px 12px',
            width: 184,
            textAlign: 'left',
            whiteSpace: 'pre-line',
            boxShadow: '0 1px 2px rgba(0, 0, 0, 0.04)',
          },
        });
      });
    }

    const edges: Edge[] = graphData.edges.map((e) => {
      const compactLabel =
        e.relation === 'PREREQUISITE_OF'
          ? 'prereq'
          : e.relation === 'TEACHES_SKILL'
            ? `teaches · ${String(e.metadata.level ?? 'practised')}`
            : e.relation === 'REQUIRED_FOR'
              ? `${String(e.metadata.importance ?? 'essential')} · ${Number(e.metadata.combined_weight ?? 1).toFixed(2)}`
              : e.relation.toLowerCase();
      return {
        id: e.id,
        source: e.source,
        target: e.target,
        label: compactLabel,
        animated: false,
        markerEnd: { type: MarkerType.ArrowClosed, width: 14, height: 14 },
        style: {
          stroke:
            e.relation === 'TEACHES_SKILL'
              ? '#15803d'
              : e.relation === 'REQUIRED_FOR'
                ? '#1d4ed8'
                : '#a3a3a3',
          strokeWidth: 1.5,
        },
        labelStyle: {
          fontSize: 11,
          fontWeight: 400,
          fontFamily: 'IBM Plex Mono, monospace',
          fill: '#525252',
        },
        labelBgStyle: { fill: '#fafafa', fillOpacity: 0.96 },
        labelBgPadding: [6, 3] as [number, number],
        labelBgBorderRadius: 4,
      };
    });

    return { flowNodes: nodes, flowEdges: edges };
  }, [graphData]);

  if (!courseCode) return null;

  return (
    <div className="fixed inset-0 z-50 flex justify-end bg-[#171717]/25">
      <div className="drawer-enter flex h-full w-full max-w-3xl flex-col border-l border-[#171717]/[0.08] bg-[#ffffff] shadow-[0_8px_32px_rgba(0,0,0,0.1)]">
        {/* Header */}
        <div className="hairline-b flex items-start justify-between gap-4 px-6 py-5">
          <div>
            <div className="flex items-center gap-2.5">
              <span className="rounded-[4px] bg-[#f4f4f5] px-2 py-0.5 font-mono text-xs text-[#525252]">
                {courseCode}
              </span>
              <h2 className="text-lg font-medium text-[#171717]">
                {explanation?.course_name ?? graphData?.course_name ?? courseCode}
              </h2>
            </div>
            <p className="mt-1.5 text-sm text-[#525252]">
              {explanation?.summary ?? graphData?.summary}
            </p>
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label="Close drawer"
            className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg text-[#737373] transition-colors duration-150 hover:bg-[#f4f4f5] hover:text-[#171717]"
          >
            <X size={16} strokeWidth={1.5} />
          </button>
        </div>

        {/* Sub-Tabs */}
        <div className="hairline-b flex items-center gap-2 bg-[#fafafa] px-6 py-2.5">
          <div className="hairline inline-flex rounded-lg bg-[#f4f4f5] p-0.5 text-xs">
            <button
              type="button"
              onClick={() => setTab('graph')}
              className={`h-7 rounded-[6px] px-3 transition-colors duration-150 ${
                tab === 'graph'
                  ? 'bg-[#ffffff] font-medium text-[#171717] shadow-[0_1px_2px_rgba(0,0,0,0.05)]'
                  : 'text-[#525252] hover:text-[#171717]'
              }`}
            >
              Graph &amp; provenance
            </button>
            <button
              type="button"
              onClick={() => setTab('trace')}
              className={`h-7 rounded-[6px] px-3 transition-colors duration-150 ${
                tab === 'trace'
                  ? 'bg-[#ffffff] font-medium text-[#171717] shadow-[0_1px_2px_rgba(0,0,0,0.05)]'
                  : 'text-[#525252] hover:text-[#171717]'
              }`}
            >
              Reasoning trace
            </button>
          </div>
        </div>

        {/* Body */}
        <div className="custom-scroll flex-1 space-y-6 overflow-y-auto p-6">
          {tab === 'graph' ? (
            <>
              {/* Moment #2: Blueprint Justification Subgraph */}
              <div className="hairline overflow-hidden rounded-xl bg-[#fafafa]">
                <div className="hairline-b flex flex-wrap items-center justify-between gap-2 bg-[#ffffff] px-4 py-2.5 text-xs">
                  <span className="font-medium text-[#171717]">
                    Justification subgraph
                  </span>
                  <div className="flex items-center gap-3 text-[#737373]">
                    <span className="flex items-center gap-1.5">
                      <span className="h-2 w-2 rounded-full bg-[#a3a3a3]" />
                      Prereq
                    </span>
                    <span className="flex items-center gap-1.5">
                      <span className="h-2 w-2 rounded-full bg-[#171717]" />
                      Course
                    </span>
                    <span className="flex items-center gap-1.5">
                      <span className="h-2 w-2 rounded-full bg-[#15803d]" />
                      Skill
                    </span>
                    <span className="flex items-center gap-1.5">
                      <span className="h-2 w-2 rounded-full bg-[#1d4ed8]" />
                      Profession
                    </span>
                  </div>
                </div>

                <div className="h-80 w-full">
                  {loading ? (
                    <div className="flex h-full items-center justify-center text-xs text-[#737373]">
                      Loading subgraph
                    </div>
                  ) : (
                    <ReactFlow
                      nodes={flowNodes}
                      edges={flowEdges}
                      fitView
                      fitViewOptions={{ padding: 0.22 }}
                      onEdgeClick={(_evt, edge) => {
                        const found = graphData?.edges.find((ge) => ge.id === edge.id) ?? null;
                        setSelectedEdge(found);
                      }}
                    >
                      <Background gap={20} size={1} color="rgba(23,23,23,0.12)" />
                      <Controls showInteractive={false} />
                    </ReactFlow>
                  )}
                </div>

                <div className="hairline-t bg-[#ffffff] px-4 py-2.5 text-xs">
                  {selectedEdge ? (
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <span className="font-mono text-[#171717]">
                        {selectedEdge.source} &rarr; [{selectedEdge.relation}] &rarr;{' '}
                        {selectedEdge.target}
                      </span>
                      <span className="text-[#525252]">{selectedEdge.provenance}</span>
                    </div>
                  ) : (
                    <span className="text-[#737373]">
                      Click any graph edge to inspect its RPS or ESCO provenance record
                    </span>
                  )}
                </div>
              </div>

              {/* Skill & Career Provenance Paths */}
              {explanation && explanation.skill_paths.length > 0 && (
                <div>
                  <h3 className="text-sm font-medium text-[#171717]">
                    Skill &amp; career provenance
                  </h3>
                  <div className="mt-3 divide-y divide-[#171717]/[0.08] rounded-xl border border-[#171717]/[0.08] bg-[#ffffff]">
                    {explanation.skill_paths.map((sp) => (
                      <div key={sp.skill_id} className="p-4 text-xs">
                        <div className="flex flex-wrap items-center justify-between gap-2">
                          <div className="flex items-center gap-2">
                            <span className="rounded-[4px] bg-[#f4f4f5] px-1.5 py-0.5 font-mono text-[#525252]">
                              {sp.skill_id}
                            </span>
                            <span className="text-sm font-medium text-[#171717]">
                              {sp.display_name}
                            </span>
                            <span className="capitalize text-[#737373]">· {sp.teach_level}</span>
                          </div>
                          {sp.advisor_reviewed && (
                            <span className="text-[#15803d]">Advisor reviewed</span>
                          )}
                        </div>
                        <div className="mt-2 space-y-1 text-[#525252]">
                          <div>RPS: {sp.teach_source}</div>
                          {sp.profession_name && (
                            <div>
                              {sp.profession_name}: {sp.importance}, weight{' '}
                              <span className="font-mono tabular text-[#171717]">
                                {sp.combined_weight?.toFixed(2)}
                              </span>{' '}
                              ({sp.job_freq_count}/10 job postings) · {sp.required_source}
                            </div>
                          )}
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Prerequisite Chain */}
              {explanation && explanation.prereq_chain.length > 0 && (
                <div>
                  <h3 className="text-sm font-medium text-[#171717]">Prerequisite chain</h3>
                  <div className="mt-3 divide-y divide-[#171717]/[0.08] rounded-xl border border-[#171717]/[0.08] bg-[#ffffff]">
                    {explanation.prereq_chain.map((step, i) => (
                      <div
                        key={i}
                        className="flex flex-wrap items-center justify-between gap-2 px-4 py-2.5 text-xs"
                      >
                        <div className="flex items-center gap-2 text-[#525252]">
                          <span className="font-mono text-[#171717]">{step.from_code}</span>
                          <span>{step.from_name}</span>
                          <span className="text-[#a3a3a3]">&rarr;</span>
                          <span className="font-mono text-[#171717]">{step.to_code}</span>
                          <span>{step.to_name}</span>
                        </div>
                        <span
                          className={`font-mono capitalize ${
                            step.status === 'passed'
                              ? 'text-[#15803d]'
                              : step.status === 'failed'
                                ? 'text-[#b91c1c]'
                                : 'text-[#1e40af]'
                          }`}
                        >
                          {step.status}
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Verified Sources */}
              {explanation && explanation.sources.length > 0 && (
                <div>
                  <h3 className="text-sm font-medium text-[#171717]">Provenance sources</h3>
                  <ul className="mt-2 space-y-1 text-xs text-[#525252]">
                    {explanation.sources.map((src, idx) => (
                      <li key={idx}>· {src}</li>
                    ))}
                  </ul>
                </div>
              )}
            </>
          ) : (
            <div className="space-y-5 text-xs">
              {reasoningTrace ? (
                <>
                  <div className="hairline rounded-xl bg-[#fafafa] p-4">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <span className="font-medium text-[#171717]">{reasoningTrace.provider}</span>
                      <span className="font-mono tabular text-[#1e40af]">
                        {reasoningTrace.solve_time_ms} ms
                      </span>
                    </div>
                    <ul className="mt-2 space-y-1 text-[#525252]">
                      {reasoningTrace.notes.map((n, i) => (
                        <li key={i}>· {n}</li>
                      ))}
                    </ul>
                  </div>

                  <div>
                    <div className="mb-2 text-sm font-medium text-[#171717]">
                      SWI-Prolog derivations
                    </div>
                    <pre className="custom-scroll overflow-x-auto rounded-xl bg-[#171717] p-4 font-mono text-xs leading-relaxed text-[#ededed]">
                      {reasoningTrace.prolog_derivations.length > 0
                        ? reasoningTrace.prolog_derivations.join('\n')
                        : '% No derivations recorded for current transcript'}
                    </pre>
                  </div>

                  <div>
                    <div className="mb-2 text-sm font-medium text-[#171717]">
                      SymPy CNF clauses
                    </div>
                    <pre className="custom-scroll overflow-x-auto rounded-xl bg-[#171717] p-4 font-mono text-xs leading-relaxed text-[#a1a1a6]">
                      {reasoningTrace.sympy_cnf_clauses.length > 0
                        ? reasoningTrace.sympy_cnf_clauses.join('\n')
                        : '# No compound prerequisite clauses required'}
                    </pre>
                  </div>

                  <div>
                    <div className="mb-2 text-sm font-medium text-[#171717]">
                      Neo4j Cypher queries
                    </div>
                    <pre className="custom-scroll overflow-x-auto rounded-xl bg-[#171717] p-4 font-mono text-xs leading-relaxed text-[#a1a1a6]">
                      {reasoningTrace.cypher_queries.join('\n\n')}
                    </pre>
                  </div>
                </>
              ) : (
                <p className="text-sm text-[#737373]">
                  Generate a study plan first to inspect the live reasoning trace
                </p>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

import type {
  CatalogResponse,
  CourseGraphResponse,
  Grade,
  HealthResponse,
  PlanGenerateRequest,
  PlanGenerateResponse,
  ReadinessCompareRequest,
  ReadinessCompareResponse,
  TopicExploreResponse,
  TranscriptEntry,
  WhatIfRequest,
  WhatIfResponse,
} from '../types/api';

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? '';

async function requestJson<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...(init?.headers ?? {}),
    },
    ...init,
  });

  if (!res.ok) {
    let detail = `${res.status} ${res.statusText}`;
    try {
      const body = await res.json();
      if (body?.detail) detail = typeof body.detail === 'string' ? body.detail : JSON.stringify(body.detail);
    } catch {
      // keep default status text
    }
    throw new Error(detail);
  }

  return res.json() as Promise<T>;
}

export const api = {
  getHealth: () => requestJson<HealthResponse>('/api/v1/health'),

  getCatalog: () => requestJson<CatalogResponse>('/api/v1/catalog'),

  generatePlan: (payload: PlanGenerateRequest) =>
    requestJson<PlanGenerateResponse>('/api/v1/plan/generate', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  simulateWhatIf: (payload: WhatIfRequest) =>
    requestJson<WhatIfResponse>('/api/v1/plan/what-if', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  compareReadiness: (payload: ReadinessCompareRequest) =>
    requestJson<ReadinessCompareResponse>('/api/v1/readiness/compare', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),

  exploreTopic: (
    topicId: string,
    transcript: TranscriptEntry[],
    skillThreshold: Grade,
    passThreshold: Grade,
  ) =>
    requestJson<TopicExploreResponse>(`/api/v1/topics/${encodeURIComponent(topicId)}/explore`, {
      method: 'POST',
      body: JSON.stringify({
        transcript,
        skill_threshold: skillThreshold,
        pass_threshold: passThreshold,
      }),
    }),

  getCourseGraph: (courseCode: string, professionId?: string | null) => {
    const query = professionId ? `?profession_id=${encodeURIComponent(professionId)}` : '';
    return requestJson<CourseGraphResponse>(
      `/api/v1/courses/${encodeURIComponent(courseCode)}/graph${query}`,
    );
  },
};

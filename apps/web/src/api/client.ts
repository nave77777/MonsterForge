import type {
  ApiError,
  AssetManifestInput,
  AssetRecord,
  PartCategory,
  Project,
  ProjectSummary,
  ProjectWrite,
  PublishInput,
  SystemInfo,
} from '@monsterforge/shared';

export class ApiRequestError extends Error {
  constructor(
    readonly status: number,
    readonly code: string,
    message: string,
    readonly details?: unknown,
  ) {
    super(message);
  }
}

/** Double-submit CSRF token: the server sets a readable cookie; we echo it in a header. */
function csrfToken() {
  const m = /(?:^|;\s*)(?:__Host-)?mf_csrf=([^;]+)/.exec(document.cookie);
  return m ? decodeURIComponent(m[1]) : '';
}

/** Shared HTTP helper (also used by the Privacy & Legal Center module). */
export async function request<T>(path: string, init: RequestInit = {}): Promise<T> {
  const headers = new Headers(init.headers);
  if (init.body && typeof init.body === 'string') headers.set('Content-Type', 'application/json');
  const method = (init.method ?? 'GET').toUpperCase();
  if (method !== 'GET' && method !== 'HEAD') {
    if (!csrfToken()) await fetch('/api/system', { credentials: 'same-origin' }); // obtain the token cookie
    headers.set('x-csrf-token', csrfToken());
  }

  const res = await fetch(`/api${path}`, { ...init, headers, credentials: 'same-origin' });
  if (res.status === 204) return undefined as T;
  const body = await res.json().catch(() => null);
  if (!res.ok) {
    const err = (body as ApiError | null)?.error;
    let message = err?.message ?? res.statusText;
    // Zod validation details → a readable "field: problem" list instead of a bare "Validation failed".
    if (Array.isArray(err?.details) && err.details.length) {
      const parts = (err.details as { path?: (string | number)[]; message?: string }[])
        .slice(0, 3)
        .map((d) => `${d.path?.join('.') || 'input'}: ${d.message ?? 'invalid'}`);
      message = `${message} — ${parts.join('; ')}`;
    }
    throw new ApiRequestError(res.status, err?.code ?? 'http_error', message, err?.details);
  }
  return body as T;
}

const json = (method: string, data: unknown): RequestInit => ({ method, body: JSON.stringify(data) });

export const api = {
  system: () => request<SystemInfo>('/system'),

  categories: () =>
    request<{ id: PartCategory; label: string; hint: string; count: number }[]>('/categories'),
  assets: (params: { category?: PartCategory; q?: string } = {}) => {
    const qs = new URLSearchParams(Object.entries(params).filter(([, v]) => v) as [string, string][]);
    return request<AssetRecord[]>(`/assets${qs.size ? `?${qs}` : ''}`);
  },
  uploadAsset: (manifest: AssetManifestInput, model: File | null, preview: File | null) => {
    const form = new FormData();
    form.append('manifest', JSON.stringify(manifest));
    if (model) form.append('model', model);
    if (preview) form.append('preview', preview);
    return request<AssetRecord>('/assets', { method: 'POST', body: form });
  },
  setAssetPreview: (id: string, image: string) =>
    request<AssetRecord>(`/assets/${encodeURIComponent(id)}/preview`, json('PUT', { image })),
  deleteAsset: (id: string) => request<void>(`/assets/${encodeURIComponent(id)}`, { method: 'DELETE' }),
  syncAssets: () =>
    request<{ registered: string[]; removed: string[]; errors: { file: string; message: string }[] }>(
      '/assets/sync',
      { method: 'POST' },
    ),

  projects: () => request<ProjectSummary[]>('/projects'),
  project: (id: string) => request<Project>(`/projects/${encodeURIComponent(id)}`),
  createProject: (data: ProjectWrite) => request<Project>('/projects', json('POST', data)),
  updateProject: (id: string, data: ProjectWrite) =>
    request<Project>(`/projects/${encodeURIComponent(id)}`, json('PUT', data)),
  duplicateProject: (id: string) =>
    request<Project>(`/projects/${encodeURIComponent(id)}/duplicate`, { method: 'POST' }),
  deleteProject: (id: string) => request<void>(`/projects/${encodeURIComponent(id)}`, { method: 'DELETE' }),
  publishProject: (id: string, data: PublishInput) =>
    request<ProjectSummary>(`/projects/${encodeURIComponent(id)}/publish`, json('POST', data)),
  unpublishProject: (id: string) => request<ProjectSummary>(`/projects/${encodeURIComponent(id)}/unpublish`, { method: 'POST' }),
  remixProject: (id: string, kind: 'remix' | 'inspiration') =>
    request<ProjectSummary>(`/projects/${encodeURIComponent(id)}/remix`, json('POST', { kind })),
};

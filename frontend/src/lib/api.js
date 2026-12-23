const API_BASE_URL = (import.meta.env.VITE_API_URL || '').replace(/\/+$/, '');
let csrfToken = null;

function resolveUrl(path) {
  if (/^https?:\/\//i.test(path)) return path;
  const normalizedPath = path.startsWith('/') ? path : `/${path}`;
  return `${API_BASE_URL}${normalizedPath}`;
}

async function ensureCsrf() {
  if (csrfToken) return csrfToken;
  const res = await fetch(resolveUrl('/api/csrf'), { credentials: 'include' });
  if (!res.ok) throw new Error('Failed to obtain CSRF token');
  const data = await res.json();
  csrfToken = data.csrfToken;
  return csrfToken;
}

export function clearCsrf() {
  csrfToken = null;
}

export async function api(path, options = {}) {
  const method = (options.method || 'GET').toUpperCase();
  const headers = new Headers(options.headers || {});

  if (!headers.has('Content-Type') && options.body && !(options.body instanceof FormData)) {
    headers.set('Content-Type', 'application/json');
  }

  if (!['GET', 'HEAD', 'OPTIONS'].includes(method)) {
    const token = await ensureCsrf();
    headers.set('X-CSRF-Token', token);
  }

  const res = await fetch(resolveUrl(path), {
    ...options,
    method,
    headers,
    credentials: 'include',
    body:
      options.body && !(options.body instanceof FormData) && typeof options.body !== 'string'
        ? JSON.stringify(options.body)
        : options.body,
  });

  if (res.status === 403) {
    // Refresh CSRF once on failure
    clearCsrf();
    if (!options._retried && !['GET', 'HEAD', 'OPTIONS'].includes(method)) {
      return api(path, { ...options, _retried: true });
    }
  }

  const contentType = res.headers.get('content-type') || '';
  const data = contentType.includes('application/json') ? await res.json() : await res.text();

  if (!res.ok) {
    const error = new Error(data?.error || data?.message || 'Request failed');
    error.status = res.status;
    error.details = data?.details;
    throw error;
  }

  return data;
}

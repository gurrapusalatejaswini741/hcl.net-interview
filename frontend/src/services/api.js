/** API client communicating securely with the FastAPI backend (never exposes Gemini keys). */
const BASE_URL = "https://hcl-net-interview.onrender.com/api";

async function request(path, options = {}) {
  const res = await fetch(`${BASE_URL}${path}`, {
    headers: { 'Content-Type': 'application/json', ...(options.headers || {}) },
    ...options,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || 'API request failed');
  }
  return res.json();
}

export const api = {
  health: () => request('/health'),
  startInterview: (payload) => request('/interview/start', { method: 'POST', body: JSON.stringify(payload) }),
  submitAnswer: (payload) => request('/interview/answer', { method: 'POST', body: JSON.stringify(payload) }),
  endInterview: (sessionId) => request(`/interview/end/${sessionId}`, { method: 'POST' }),
  startMockTest: (payload) => request('/mocktest/start', { method: 'POST', body: JSON.stringify(payload) }),
  submitMockTest: (payload) => request('/mocktest/submit', { method: 'POST', body: JSON.stringify(payload) }),
  listQuestions: (params = {}) => {
    const qs = new URLSearchParams(params).toString();
    return request(`/questions${qs ? `?${qs}` : ''}`);
  },
  getAnalytics: () => request('/analytics/dashboard'),
};

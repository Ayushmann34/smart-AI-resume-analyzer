import axios from 'axios';

const API = axios.create({ baseURL: 'http://localhost:5000/api' });

API.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

API.interceptors.response.use(
  (res) => res,
  (err) => {
    if (err.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(err);
  }
);

export const auth = {
  signup: (data) => API.post('/auth/signup', data),
  login: (data) => API.post('/auth/login', data),
  me: () => API.get('/auth/me'),
  updateProfile: (data) => API.put('/auth/profile', data),
};

export const resume = {
  upload: (file) => {
    const fd = new FormData();
    fd.append('file', file);
    return API.post('/resume/upload', fd, { headers: { 'Content-Type': 'multipart/form-data' } });
  },
  list: () => API.get('/resume/list'),
  get: (id) => API.get(`/resume/${id}`),
  delete: (id) => API.delete(`/resume/${id}`),
};

export const analysis = {
  analyze: (resumeId, jobRole) => API.post(`/analysis/analyze/${resumeId}`, { job_role: jobRole }),
  history: () => API.get('/analysis/history'),
  get: (id) => API.get(`/analysis/${id}`),
};

export const jobs = {
  roles: () => API.get('/jobs/roles'),
};

export default API;

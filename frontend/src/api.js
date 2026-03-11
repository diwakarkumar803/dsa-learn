import axios from 'axios'

const api = axios.create({ baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8001' })

export const fetchLessons = () => api.get('/api/lessons').then(r => r.data)
export const fetchLesson = (id) => api.get(`/api/lessons/${id}`).then(r => r.data)
export const runCode = (code, lesson_id, ds_type) =>
  api.post('/api/run', { code, lesson_id, ds_type }).then(r => r.data)

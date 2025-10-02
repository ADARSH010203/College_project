import axios from 'axios'
import { getAuthToken, clearAuthToken } from './auth'

// Create axios instance
const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
  timeout: 10000,
})

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    const token = getAuthToken()
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor to handle auth errors
api.interceptors.response.use(
  (response) => {
    return response
  },
  (error) => {
    if (error.response?.status === 401) {
      clearAuthToken()
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

// Auth endpoints
export const register = (data) => api.post('/api/v1/auth/register', data)
export const login = (data) => api.post('/api/v1/auth/login', data)

// Upload endpoints
export const uploadFile = (formData) => api.post('/api/v1/upload', formData, {
  headers: {
    'Content-Type': 'multipart/form-data',
  },
})

// Task endpoints
export const getTaskStatus = (taskId) => api.get(`/api/v1/task/${taskId}`)

// Analysis endpoints
export const getAnalysis = (fileId) => api.get(`/api/v1/analysis/${fileId}`)

// QA endpoints
export const askQuestion = (data) => api.post('/api/v1/qa', data)

// Delete endpoints
export const deleteFile = (data) => api.post('/api/v1/delete', data)

export default api
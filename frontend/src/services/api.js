import axios from 'axios'
import { useToast } from 'vue-toastification'

const toast = useToast()

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Request interceptor
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor
api.interceptors.response.use(
  (response) => {
    return response
  },
  (error) => {
    // Don't auto-redirect on 401 - let the auth store handle it
    if (error.response?.status >= 500) {
      toast.error('Server error occurred. Please try again later.')
    } else if (error.response?.status !== 401 && error.response?.data?.message) {
      toast.error(error.response.data.message)
    } else if (!error.response && error.message && !error.message.includes('timeout')) {
      // Only show network errors that aren't timeouts
      toast.error('Network error. Please check your connection.')
    }
    return Promise.reject(error)
  }
)

export default api

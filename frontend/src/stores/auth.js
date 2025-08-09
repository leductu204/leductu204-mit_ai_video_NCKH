import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '@/services/api'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(null)
  const token = ref(localStorage.getItem('token'))
  const loading = ref(false)
  const initializing = ref(false)

  const isAuthenticated = computed(() => !!token.value && !!user.value)
  const isAdmin = computed(() => user.value?.role === 'admin')

  const initializeAuth = async () => {
    if (initializing.value) return // Prevent multiple initialization calls
    
    if (token.value && !user.value) {
      initializing.value = true
      try {
        const response = await api.get('/auth/me')
        user.value = response.data
        console.log('Auth initialized successfully:', user.value)
      } catch (error) {
        console.error('Failed to initialize auth:', error)
        // Only clear token if it's invalid (401/403), not on network errors
        if (error.response?.status === 401 || error.response?.status === 403) {
          token.value = null
          user.value = null
          localStorage.removeItem('token')
        }
      } finally {
        initializing.value = false
      }
    }
  }

  const login = async (credentials) => {
    loading.value = true
    try {
      const response = await api.post('/auth/login', credentials)
      
      token.value = response.data.token
      user.value = response.data.user
      localStorage.setItem('token', response.data.token)

      return response.data
    } catch (error) {
      throw error
    } finally {
      loading.value = false
    }
  }

  const loginWithGoogle = async () => {
    loading.value = true
    try {
      // Import Google Auth service
      const { googleAuth } = await import('@/services/auth')
      const googleResult = await googleAuth.signIn()

      // Send Google token to backend for verification
      console.log('Google sign-in result:', googleResult)
      const response = await api.post('/auth/google', { token: googleResult.token })
      console.log('Backend response:', response.data)
      
      token.value = response.data.token
      user.value = response.data.user
      localStorage.setItem('token', response.data.token)
      localStorage.removeItem('mockUser') // Clean up any mock data

      return response.data
    } catch (error) {
      throw error
    } finally {
      loading.value = false
    }
  }

  const logout = () => {
    user.value = null
    token.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('mockUser')
  }

  const updateUser = (userData) => {
    user.value = { ...user.value, ...userData }
  }

  return {
    user,
    token,
    loading,
    initializing,
    isAuthenticated,
    isAdmin,
    initializeAuth,
    login,
    loginWithGoogle,
    logout,
    updateUser
  }
})

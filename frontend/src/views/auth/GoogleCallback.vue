<template>
  <div class="min-h-screen flex items-center justify-center bg-gray-50 dark:bg-dark-900">
    <div class="max-w-md w-full space-y-8">
      <div class="text-center">
        <div class="mx-auto h-12 w-12 flex items-center justify-center rounded-full bg-primary-100 dark:bg-primary-900">
          <Loader2 v-if="loading" class="h-6 w-6 text-primary-600 dark:text-primary-400 animate-spin" />
          <CheckCircle v-else-if="success" class="h-6 w-6 text-green-600" />
          <XCircle v-else class="h-6 w-6 text-red-600" />
        </div>
        
        <h2 class="mt-6 text-center text-3xl font-extrabold text-gray-900 dark:text-white">
          <span v-if="loading">Processing...</span>
          <span v-else-if="success">Success!</span>
          <span v-else>Authentication Failed</span>
        </h2>
        
        <p class="mt-2 text-center text-sm text-gray-600 dark:text-gray-400">
          <span v-if="loading">Please wait while we complete your sign-in</span>
          <span v-else-if="success">Redirecting to dashboard...</span>
          <span v-else>{{ errorMessage }}</span>
        </p>
        
        <div v-if="!loading && !success" class="mt-6">
          <button
            @click="goToLogin"
            class="btn-primary"
          >
            Back to Login
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { Loader2, CheckCircle, XCircle } from 'lucide-vue-next'
import { useAuthStore } from '@/stores/auth'
import { useToast } from 'vue-toastification'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()
const toast = useToast()

const loading = ref(true)
const success = ref(false)
const errorMessage = ref('')

const goToLogin = () => {
  router.push('/login')
}

onMounted(async () => {
  try {
    console.log('Route query params:', route.query)
    // Check if we have authorization code from Google OAuth
    const code = route.query.code
    const error = route.query.error
    
    console.log('Authorization Code:', code)
    console.log('Error:', error)
    
    if (error) {
      throw new Error(`Google OAuth error: ${error}`)
    }
    
    if (code) {
      console.log('Authorization code received, exchanging for tokens...')
      
      // Send authorization code to backend to exchange for access token and get JWT
      const authResponse = await fetch('/api/auth/google/exchange', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({ code: code })
      })
      
      if (!authResponse.ok) {
        const errorData = await authResponse.text()
        throw new Error(`Failed to authenticate with backend: ${errorData}`)
      }
      
      const authData = await authResponse.json()
      console.log('Backend auth response:', authData)
      
      authStore.token = authData.token
      authStore.user = authData.user
      localStorage.setItem('token', authData.token)
      localStorage.removeItem('mockUser') // Clean up any mock data
      
      success.value = true
      toast.success('Successfully signed in with Google!')
      
      setTimeout(() => {
        router.push('/dashboard')
      }, 1500)
      
    } else {
      throw new Error('No authorization code received from Google OAuth')
    }
    
  } catch (error) {
    console.error('Google OAuth callback error:', error)
    errorMessage.value = error.message || 'Authentication failed'
    success.value = false
    toast.error('Failed to complete Google sign-in')
  } finally {
    loading.value = false
  }
})
</script>

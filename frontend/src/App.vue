<template>
  <div id="app" class="min-h-screen bg-gray-50 dark:bg-dark-900">
    <router-view />
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const authStore = useAuthStore()
const router = useRouter()
const isInitializing = ref(true)

onMounted(async () => {
  try {
    // Initialize auth state from localStorage
    await authStore.initializeAuth()
    console.log('Auth initialization completed')
  } catch (error) {
    console.error('Auth initialization failed:', error)
  } finally {
    isInitializing.value = false
  }
})
</script>

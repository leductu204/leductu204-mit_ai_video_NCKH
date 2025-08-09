<template>
  <MainLayout>
    <div class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
      <!-- Header -->
      <div class="px-4 py-6 sm:px-0">
        <h1 class="text-3xl font-bold text-gray-900 dark:text-white">Dashboard</h1>
        <p class="mt-2 text-gray-600 dark:text-gray-400">
          Create amazing videos with AI
        </p>
      </div>
      
      <!-- User Metrics Cards -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <MetricCard
          title="Available Credits"
          :value="userStore.credits"
          sub-text="Refreshes monthly"
          :icon="Coins"
          icon-color="primary"
          action-link="Upgrade Plan"
          @action="handleUpgradeClick"
        />
        
        <MetricCard
          title="Videos Generated"
          :value="userStore.usage.videosGenerated"
          :icon="Video"
          icon-color="green"
        />
        
        <MetricCard
          title="Credits Used"
          :value="userStore.usage.creditsUsed"
          :icon="TrendingUp"
          icon-color="orange"
        />
      </div>
      
      <!-- Create New Video CTA -->
      <div class="mb-8">
        <div class="text-center">
          <button
            @click="showWizard = true"
            class="bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-3 px-6 rounded-lg text-lg transition-colors inline-flex items-center"
          >
            <Plus class="h-5 w-5 mr-2" />
            Create New Video
          </button>
          <p class="mt-2 text-sm text-gray-600 dark:text-gray-400">
            Use our step-by-step wizard to create professional videos
          </p>
        </div>
      </div>
      
      <!-- Main Content -->
      <div class="grid grid-cols-1 lg:grid-cols-1 gap-8">
        <!-- Recent Videos Section -->
        <div class="card p-6">
          <div class="flex items-center justify-between mb-6">
            <h2 class="text-xl font-semibold text-gray-900 dark:text-white">Recent Videos</h2>
            <button
              @click="$router.push('/my-projects')"
              class="text-primary-600 hover:text-primary-700 dark:text-primary-400 text-sm font-medium"
            >
              View All
            </button>
          </div>
          
          <!-- Empty State -->
          <div v-if="recentVideos.length === 0" class="text-center py-12">
            <Video class="mx-auto h-16 w-16 text-gray-400 mb-4" />
            <h3 class="text-lg font-medium text-gray-900 dark:text-white mb-2">No videos generated yet</h3>
            <p class="text-sm text-gray-500 dark:text-gray-400 mb-4">
              Get started by creating your first video with our AI-powered wizard
            </p>
            <button
              @click="showWizard = true"
              class="btn-primary"
            >
              <Plus class="h-4 w-4 mr-2" />
              Create Your First Video
            </button>
          </div>
          
          <!-- Video List -->
          <div v-else class="space-y-3">
            <VideoCard
              v-for="video in recentVideos.slice(0, 5)"
              :key="video.id"
              :video-id="video.id"
              :title="video.subject"
              :thumbnail-url="video.thumbnailUrl"
              :duration="video.duration"
              :status="video.status"
              :created-at="video.createdAt"
              @play="playVideo"
              @download="downloadVideo"
              @delete="deleteVideo"
            />
          </div>
        </div>
      </div>
    </div>
    
    <!-- Video Creation Wizard -->
    <VideoWizard 
      v-if="showWizard" 
      @close="showWizard = false" 
      @video-generated="onVideoGenerated"
    />
  </MainLayout>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Video, Coins, TrendingUp, Plus } from 'lucide-vue-next'
import MainLayout from '@/layouts/MainLayout.vue'
import MetricCard from '@/components/MetricCard.vue'
import VideoCard from '@/components/VideoCard.vue'
import VideoWizard from '@/components/VideoWizard.vue'
import { useUserStore } from '@/stores/user'
import { useToast } from 'vue-toastification'
import api from '@/services/api'

const userStore = useUserStore()
const toast = useToast()

const showWizard = ref(false)
const recentVideos = ref([])

const handleUpgradeClick = () => {
  // TODO: Implement upgrade functionality
  toast.info('Upgrade functionality will be implemented')
}

const onVideoGenerated = (videoData) => {
  // Add the new video to recent videos list
  recentVideos.value.unshift({
    id: videoData.id,
    subject: videoData.subject || 'New Video',
    status: 'processing',
    createdAt: new Date().toLocaleDateString(),
    duration: videoData.duration || 60,
    thumbnailUrl: videoData.thumbnailUrl || ''
  })
  
  toast.success('Video generation started! Check back soon for your completed video.')
}

const playVideo = (videoId) => {
  // TODO: Implement video playback
  toast.info('Video playback will be implemented')
}

const downloadVideo = (videoId) => {
  // TODO: Implement video download
  toast.info('Download functionality will be implemented')
}

const deleteVideo = (videoId) => {
  // TODO: Implement video deletion
  const videoIndex = recentVideos.value.findIndex(v => v.id === videoId)
  if (videoIndex !== -1) {
    recentVideos.value.splice(videoIndex, 1)
    toast.success('Video deleted successfully')
  }
}

onMounted(async () => {
  // Load user data
  await userStore.fetchUserData()
  
  // Load recent videos - TODO: Replace with actual API call
  // For now, using mock data
  recentVideos.value = [
    {
      id: 1,
      subject: 'Benefits of Daily Exercise',
      status: 'completed',
      createdAt: '2 days ago',
      duration: 120,
      thumbnailUrl: ''
    },
    {
      id: 2,
      subject: 'Introduction to Artificial Intelligence',
      status: 'processing',
      createdAt: '1 day ago',
      duration: 180,
      thumbnailUrl: ''
    }
  ]
})
</script>

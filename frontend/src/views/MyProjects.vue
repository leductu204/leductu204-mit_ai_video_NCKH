<template>
  <MainLayout>
    <div class="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
      <!-- Header -->
      <div class="px-4 py-6 sm:px-0">
        <h1 class="text-3xl font-bold text-gray-900 dark:text-white">My Projects</h1>
        <p class="mt-2 text-gray-600 dark:text-gray-400">
          Manage and organize all your generated videos
        </p>
      </div>
      
      <!-- Filters and Search -->
      <div class="mb-6 flex flex-col sm:flex-row gap-4 justify-between items-start sm:items-center">
        <!-- Search -->
        <div class="relative flex-1 max-w-md">
          <Search class="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-gray-400" />
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search videos..."
            class="input pl-10"
          />
        </div>
        
        <!-- Filters -->
        <div class="flex gap-3">
          <!-- Status Filter -->
          <select v-model="statusFilter" class="input w-auto">
            <option value="">All Status</option>
            <option value="completed">Completed</option>
            <option value="processing">Processing</option>
            <option value="failed">Failed</option>
            <option value="pending">Pending</option>
          </select>
          
          <!-- Sort -->
          <select v-model="sortBy" class="input w-auto">
            <option value="createdAt">Date Created</option>
            <option value="title">Title</option>
            <option value="duration">Duration</option>
            <option value="status">Status</option>
          </select>
          
          <!-- Sort Order -->
          <button
            @click="sortOrder = sortOrder === 'asc' ? 'desc' : 'asc'"
            class="btn-secondary px-3"
            :title="sortOrder === 'asc' ? 'Sort Ascending' : 'Sort Descending'"
          >
            <ArrowUpDown class="h-4 w-4" />
          </button>
        </div>
      </div>
      
      <!-- Videos Grid -->
      <div v-if="loading" class="text-center py-12">
        <Loader2 class="animate-spin h-8 w-8 text-gray-400 mx-auto mb-4" />
        <p class="text-gray-500 dark:text-gray-400">Loading your videos...</p>
      </div>
      
      <div v-else-if="filteredVideos.length === 0" class="text-center py-12">
        <Video class="mx-auto h-16 w-16 text-gray-400 mb-4" />
        <h3 class="text-lg font-medium text-gray-900 dark:text-white mb-2">
          {{ searchQuery || statusFilter ? 'No videos match your filters' : 'No videos yet' }}
        </h3>
        <p class="text-sm text-gray-500 dark:text-gray-400 mb-4">
          {{ searchQuery || statusFilter ? 'Try adjusting your search or filters' : 'Create your first video to get started' }}
        </p>
        <button
          v-if="!searchQuery && !statusFilter"
          @click="$router.push('/dashboard')"
          class="btn-primary"
        >
          <Plus class="h-4 w-4 mr-2" />
          Create Video
        </button>
      </div>
      
      <div v-else class="space-y-4">
        <VideoCard
          v-for="video in filteredVideos"
          :key="video.id"
          :video-id="video.id"
          :title="video.title"
          :thumbnail-url="video.thumbnailUrl"
          :duration="video.duration"
          :status="video.status"
          :created-at="video.createdAt"
          @play="playVideo"
          @download="downloadVideo"
          @delete="deleteVideo"
        />
      </div>
      
      <!-- Pagination (if needed) -->
      <div v-if="filteredVideos.length > 0" class="mt-8 flex justify-center">
        <p class="text-sm text-gray-500 dark:text-gray-400">
          Showing {{ filteredVideos.length }} of {{ allVideos.length }} videos
        </p>
      </div>
    </div>
  </MainLayout>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { Search, ArrowUpDown, Video, Plus, Loader2 } from 'lucide-vue-next'
import MainLayout from '@/layouts/MainLayout.vue'
import VideoCard from '@/components/VideoCard.vue'
import { useToast } from 'vue-toastification'
import api from '@/services/api'

const toast = useToast()

const loading = ref(false)
const searchQuery = ref('')
const statusFilter = ref('')
const sortBy = ref('createdAt')
const sortOrder = ref('desc')
const allVideos = ref([])

const filteredVideos = computed(() => {
  let videos = [...allVideos.value]
  
  // Apply search filter
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase()
    videos = videos.filter(video => 
      video.title.toLowerCase().includes(query) ||
      video.subject?.toLowerCase().includes(query)
    )
  }
  
  // Apply status filter
  if (statusFilter.value) {
    videos = videos.filter(video => video.status === statusFilter.value)
  }
  
  // Apply sorting
  videos.sort((a, b) => {
    let aValue = a[sortBy.value]
    let bValue = b[sortBy.value]
    
    // Handle different data types
    if (sortBy.value === 'createdAt') {
      aValue = new Date(aValue)
      bValue = new Date(bValue)
    } else if (typeof aValue === 'string') {
      aValue = aValue.toLowerCase()
      bValue = bValue.toLowerCase()
    }
    
    if (sortOrder.value === 'asc') {
      return aValue > bValue ? 1 : -1
    } else {
      return aValue < bValue ? 1 : -1
    }
  })
  
  return videos
})

const fetchVideos = async () => {
  loading.value = true
  try {
    // TODO: Replace with actual API call
    // const response = await api.get('/videos')
    // allVideos.value = response.data.videos
    
    // Mock data for now
    allVideos.value = [
      {
        id: 1,
        title: 'Benefits of Daily Exercise',
        subject: 'Benefits of Daily Exercise',
        status: 'completed',
        createdAt: '2024-01-15T10:30:00Z',
        duration: 120,
        thumbnailUrl: ''
      },
      {
        id: 2,
        title: 'Introduction to Artificial Intelligence',
        subject: 'Introduction to Artificial Intelligence',
        status: 'processing',
        createdAt: '2024-01-14T15:45:00Z',
        duration: 180,
        thumbnailUrl: ''
      },
      {
        id: 3,
        title: 'Healthy Cooking Tips',
        subject: 'Healthy Cooking Tips',
        status: 'completed',
        createdAt: '2024-01-13T09:15:00Z',
        duration: 95,
        thumbnailUrl: ''
      },
      {
        id: 4,
        title: 'Climate Change Solutions',
        subject: 'Climate Change Solutions',
        status: 'failed',
        createdAt: '2024-01-12T14:20:00Z',
        duration: 150,
        thumbnailUrl: ''
      },
      {
        id: 5,
        title: 'Digital Marketing Basics',
        subject: 'Digital Marketing Basics',
        status: 'completed',
        createdAt: '2024-01-11T11:00:00Z',
        duration: 200,
        thumbnailUrl: ''
      }
    ]
  } catch (error) {
    console.error('Failed to fetch videos:', error)
    toast.error('Failed to load videos')
  } finally {
    loading.value = false
  }
}

const playVideo = (videoId) => {
  // TODO: Implement video playback
  toast.info('Video playback will be implemented')
}

const downloadVideo = (videoId) => {
  // TODO: Implement video download
  toast.info('Download functionality will be implemented')
}

const deleteVideo = async (videoId) => {
  if (!confirm('Are you sure you want to delete this video?')) return
  
  try {
    // TODO: Implement actual API call
    // await api.delete(`/videos/${videoId}`)
    
    const index = allVideos.value.findIndex(v => v.id === videoId)
    if (index !== -1) {
      allVideos.value.splice(index, 1)
      toast.success('Video deleted successfully')
    }
  } catch (error) {
    console.error('Failed to delete video:', error)
    toast.error('Failed to delete video')
  }
}

onMounted(() => {
  fetchVideos()
})
</script>

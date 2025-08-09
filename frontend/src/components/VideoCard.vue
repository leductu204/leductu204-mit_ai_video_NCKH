<template>
  <div class="flex items-center justify-between p-4 bg-gray-50 dark:bg-dark-700 rounded-lg hover:bg-gray-100 dark:hover:bg-dark-600 transition-colors">
    <div class="flex items-center space-x-4">
      <!-- Thumbnail -->
      <div class="flex-shrink-0">
        <div v-if="thumbnailUrl" class="w-16 h-12 rounded-lg overflow-hidden">
          <img :src="thumbnailUrl" :alt="title" class="w-full h-full object-cover" />
        </div>
        <div v-else class="w-16 h-12 bg-gray-200 dark:bg-dark-800 rounded-lg flex items-center justify-center">
          <Video class="h-6 w-6 text-gray-400" />
        </div>
      </div>
      
      <!-- Video Info -->
      <div class="flex-1 min-w-0">
        <p class="font-medium text-gray-900 dark:text-white truncate">{{ title }}</p>
        <div class="flex items-center space-x-4 mt-1">
          <p v-if="duration" class="text-sm text-gray-500 dark:text-gray-400">{{ formattedDuration }}</p>
          <p class="text-sm text-gray-500 dark:text-gray-400">{{ createdAt }}</p>
        </div>
      </div>
    </div>
    
    <!-- Status and Actions -->
    <div class="flex items-center space-x-3">
      <!-- Status Badge -->
      <span class="px-2 py-1 text-xs font-medium rounded-full" :class="statusClass">
        {{ status }}
      </span>
      
      <!-- Action Buttons -->
      <div class="flex items-center space-x-2">
        <button
          v-if="status === 'completed'"
          @click="$emit('play', videoId)"
          class="text-primary-600 hover:text-primary-700 dark:text-primary-400 p-1 rounded transition-colors"
          title="Play video"
        >
          <Play class="h-4 w-4" />
        </button>
        
        <button
          v-if="status === 'completed'"
          @click="$emit('download', videoId)"
          class="text-green-600 hover:text-green-700 dark:text-green-400 p-1 rounded transition-colors"
          title="Download video"
        >
          <Download class="h-4 w-4" />
        </button>
        
        <button
          @click="$emit('delete', videoId)"
          class="text-red-600 hover:text-red-700 dark:text-red-400 p-1 rounded transition-colors"
          title="Delete video"
        >
          <Trash2 class="h-4 w-4" />
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { Video, Play, Download, Trash2 } from 'lucide-vue-next'

const props = defineProps({
  videoId: {
    type: [String, Number],
    required: true
  },
  title: {
    type: String,
    required: true
  },
  thumbnailUrl: {
    type: String,
    default: ''
  },
  duration: {
    type: Number,
    default: null
  },
  status: {
    type: String,
    required: true,
    validator: (value) => ['completed', 'processing', 'failed', 'pending'].includes(value)
  },
  createdAt: {
    type: String,
    required: true
  }
})

defineEmits(['play', 'download', 'delete'])

const statusClass = computed(() => {
  switch (props.status) {
    case 'completed':
      return 'bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-300'
    case 'processing':
      return 'bg-yellow-100 text-yellow-800 dark:bg-yellow-900 dark:text-yellow-300'
    case 'failed':
      return 'bg-red-100 text-red-800 dark:bg-red-900 dark:text-red-300'
    case 'pending':
      return 'bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-300'
    default:
      return 'bg-gray-100 text-gray-800 dark:bg-gray-900 dark:text-gray-300'
  }
})

const formattedDuration = computed(() => {
  if (!props.duration) return ''
  
  const minutes = Math.floor(props.duration / 60)
  const seconds = props.duration % 60
  
  if (minutes > 0) {
    return `${minutes}:${seconds.toString().padStart(2, '0')}`
  }
  return `${seconds}s`
})
</script>

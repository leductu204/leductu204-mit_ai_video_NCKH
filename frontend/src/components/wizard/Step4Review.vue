<template>
  <div class="space-y-6">
    <div>
      <h3 class="text-lg font-medium text-gray-900 dark:text-white mb-4">Review & Generate</h3>
      <p class="text-sm text-gray-600 dark:text-gray-400 mb-6">
        Review your video settings and generate your video.
      </p>
    </div>
    
    <!-- Script Review -->
    <div class="review-section">
      <div class="flex items-center justify-between mb-3">
        <h4 class="text-md font-medium text-gray-900 dark:text-white">Script</h4>
        <button
          @click="wizardStore.goToStep(1)"
          class="text-primary-600 hover:text-primary-700 dark:text-primary-400 text-sm"
        >
          Edit
        </button>
      </div>
      <div class="review-content">
        <div class="mb-3">
          <p class="text-sm font-medium text-gray-700 dark:text-gray-300">Mode:</p>
          <p class="text-gray-900 dark:text-white">
            {{ wizardStore.script.mode === 'ai-generate' ? 'AI Generated' : 'Manual Input' }}
          </p>
        </div>
        <div v-if="wizardStore.script.mode === 'ai-generate'" class="mb-3">
          <p class="text-sm font-medium text-gray-700 dark:text-gray-300">Subject:</p>
          <p class="text-gray-900 dark:text-white">{{ wizardStore.script.subject }}</p>
        </div>
        <div>
          <p class="text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            {{ wizardStore.script.mode === 'ai-generate' ? 'Generated Script:' : 'Manual Script:' }}
          </p>
          <div class="bg-gray-50 dark:bg-dark-700 rounded-lg p-3 max-h-32 overflow-y-auto">
            <p class="text-sm text-gray-900 dark:text-white whitespace-pre-wrap">
              {{ wizardStore.script.mode === 'ai-generate' ? wizardStore.script.generatedScript : wizardStore.script.manualScript }}
            </p>
          </div>
        </div>
        <div v-if="wizardStore.script.keywords" class="mt-3">
          <p class="text-sm font-medium text-gray-700 dark:text-gray-300">Keywords:</p>
          <p class="text-sm text-gray-600 dark:text-gray-400">{{ wizardStore.script.keywords }}</p>
        </div>
      </div>
    </div>
    
    <!-- Video Settings Review -->
    <div class="review-section">
      <div class="flex items-center justify-between mb-3">
        <h4 class="text-md font-medium text-gray-900 dark:text-white">Video Settings</h4>
        <button
          @click="wizardStore.goToStep(2)"
          class="text-primary-600 hover:text-primary-700 dark:text-primary-400 text-sm"
        >
          Edit
        </button>
      </div>
      <div class="review-content">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <p class="text-sm font-medium text-gray-700 dark:text-gray-300">Video Source:</p>
            <p class="text-gray-900 dark:text-white">
              {{ wizardStore.videoSettings.source === 'ai-generated' ? 'AI-Generated Visuals' : 'User Uploaded Content' }}
            </p>
          </div>
          <div>
            <p class="text-sm font-medium text-gray-700 dark:text-gray-300">Aspect Ratio:</p>
            <p class="text-gray-900 dark:text-white flex items-center">
              <component :is="getAspectRatioIcon(wizardStore.videoSettings.aspectRatio)" class="h-4 w-4 mr-2" />
              {{ wizardStore.videoSettings.aspectRatio }}
            </p>
          </div>
          <div>
            <p class="text-sm font-medium text-gray-700 dark:text-gray-300">Duration:</p>
            <p class="text-gray-900 dark:text-white">{{ formatDuration(wizardStore.videoSettings.duration) }}</p>
          </div>
          <div v-if="wizardStore.videoSettings.source === 'upload' && wizardStore.videoSettings.uploadedFile">
            <p class="text-sm font-medium text-gray-700 dark:text-gray-300">Uploaded Files:</p>
            <p class="text-gray-900 dark:text-white">{{ wizardStore.videoSettings.uploadedFile.length }} file(s)</p>
          </div>
        </div>
      </div>
    </div>
    
    <!-- Audio Settings Review -->
    <div class="review-section">
      <div class="flex items-center justify-between mb-3">
        <h4 class="text-md font-medium text-gray-900 dark:text-white">Audio & Subtitles</h4>
        <button
          @click="wizardStore.goToStep(3)"
          class="text-primary-600 hover:text-primary-700 dark:text-primary-400 text-sm"
        >
          Edit
        </button>
      </div>
      <div class="review-content">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <p class="text-sm font-medium text-gray-700 dark:text-gray-300">Voice:</p>
            <p class="text-gray-900 dark:text-white">{{ getVoiceLabel(wizardStore.audioSettings.voice) }}</p>
          </div>
          <div>
            <p class="text-sm font-medium text-gray-700 dark:text-gray-300">Volume:</p>
            <p class="text-gray-900 dark:text-white">{{ Math.round(wizardStore.audioSettings.volume * 100) }}%</p>
          </div>
          <div>
            <p class="text-sm font-medium text-gray-700 dark:text-gray-300">Speech Rate:</p>
            <p class="text-gray-900 dark:text-white">{{ wizardStore.audioSettings.rate }}x</p>
          </div>
          <div>
            <p class="text-sm font-medium text-gray-700 dark:text-gray-300">Subtitles:</p>
            <p class="text-gray-900 dark:text-white">
              {{ wizardStore.audioSettings.enableSubtitles ? 'Enabled' : 'Disabled' }}
            </p>
          </div>
        </div>
        
        <div v-if="wizardStore.audioSettings.enableSubtitles" class="mt-4 p-3 bg-gray-50 dark:bg-dark-700 rounded-lg">
          <p class="text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">Subtitle Settings:</p>
          <div class="grid grid-cols-2 md:grid-cols-4 gap-3 text-sm">
            <div>
              <span class="text-gray-600 dark:text-gray-400">Size:</span>
              <span class="text-gray-900 dark:text-white ml-1">{{ wizardStore.audioSettings.subtitleSettings.fontSize }}px</span>
            </div>
            <div>
              <span class="text-gray-600 dark:text-gray-400">Position:</span>
              <span class="text-gray-900 dark:text-white ml-1 capitalize">{{ wizardStore.audioSettings.subtitleSettings.position }}</span>
            </div>
            <div>
              <span class="text-gray-600 dark:text-gray-400">Font Color:</span>
              <span class="text-gray-900 dark:text-white ml-1">{{ wizardStore.audioSettings.subtitleSettings.fontColor }}</span>
            </div>
            <div>
              <span class="text-gray-600 dark:text-gray-400">Background:</span>
              <span class="text-gray-900 dark:text-white ml-1">{{ wizardStore.audioSettings.subtitleSettings.backgroundColor }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
    
    <!-- Credit Cost -->
    <div class="bg-primary-50 dark:bg-primary-900/20 border border-primary-200 dark:border-primary-800 rounded-lg p-4">
      <div class="flex items-center justify-between">
        <div>
          <p class="text-sm font-medium text-primary-900 dark:text-primary-100">Estimated Credit Cost</p>
          <p class="text-xs text-primary-700 dark:text-primary-300">Based on video duration and settings</p>
        </div>
        <div class="text-right">
          <p class="text-2xl font-bold text-primary-900 dark:text-primary-100">{{ estimatedCost }}</p>
          <p class="text-xs text-primary-700 dark:text-primary-300">credits</p>
        </div>
      </div>
    </div>
    
    <!-- Warning for insufficient credits -->
    <div v-if="!hasEnoughCredits" class="bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-lg p-4">
      <div class="flex items-start">
        <AlertCircle class="h-5 w-5 text-red-500 mt-0.5 mr-3 flex-shrink-0" />
        <div>
          <p class="text-sm font-medium text-red-900 dark:text-red-100">Insufficient Credits</p>
          <p class="text-xs text-red-700 dark:text-red-300 mt-1">
            You need {{ estimatedCost }} credits but only have {{ userStore.credits }} available.
            Please reduce video duration or upgrade your plan.
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { Monitor, Smartphone, Square, AlertCircle } from 'lucide-vue-next'
import { useVideoWizardStore } from '@/stores/videoWizard'
import { useUserStore } from '@/stores/user'

const wizardStore = useVideoWizardStore()
const userStore = useUserStore()

const voiceLabels = {
  'alloy': 'Alloy - Neutral, balanced voice',
  'echo': 'Echo - Warm, engaging voice',
  'fable': 'Fable - Clear, professional voice',
  'onyx': 'Onyx - Deep, authoritative voice',
  'nova': 'Nova - Friendly, approachable voice',
  'shimmer': 'Shimmer - Bright, energetic voice'
}

const scriptCharCount = computed(() => {
  if (wizardStore.script.mode === 'ai-generate') {
    return wizardStore.script.generatedScript.length
  } else {
    return wizardStore.script.manualScript.length
  }
})

const estimatedCost = computed(() => {
  // Base cost calculation based on script character count
  let baseCost = 100 // Default fallback
  
  // Calculate cost based on character count
  const charCount = scriptCharCount.value
  if (charCount <= 500) {
    baseCost = 100
  } else if (charCount <= 1000) {
    baseCost = 200
  } else {
    baseCost = 500
  }
  
  // Additional costs
  const subtitleCost = wizardStore.audioSettings.enableSubtitles ? 50 : 0
  const uploadCost = wizardStore.videoSettings.source === 'upload' ? 100 : 0
  
  return baseCost + subtitleCost + uploadCost
})

const hasEnoughCredits = computed(() => {
  return userStore.credits >= estimatedCost.value
})

const getVoiceLabel = (voiceValue) => {
  return voiceLabels[voiceValue] || voiceValue
}

const getAspectRatioIcon = (ratio) => {
  switch (ratio) {
    case '16:9': return Monitor
    case '9:16': return Smartphone
    case '1:1': return Square
    default: return Monitor
  }
}

const formatDuration = (seconds) => {
  const minutes = Math.floor(seconds / 60)
  const remainingSeconds = seconds % 60
  
  if (minutes > 0) {
    return `${minutes}m ${remainingSeconds}s`
  }
  return `${seconds}s`
}
</script>

<style scoped>
.review-section {
  @apply border border-gray-200 dark:border-dark-600 rounded-lg p-4;
}

.review-content {
  @apply space-y-3;
}
</style>

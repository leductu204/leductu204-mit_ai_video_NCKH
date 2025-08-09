<template>
  <div class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
    <div class="bg-white dark:bg-dark-800 rounded-lg shadow-xl w-full max-w-4xl mx-4 max-h-[90vh] overflow-hidden">
      <!-- Header -->
      <div class="px-6 py-4 border-b border-gray-200 dark:border-dark-600">
        <div class="flex items-center justify-between">
          <h2 class="text-xl font-semibold text-gray-900 dark:text-white">Create New Video</h2>
          <button
            @click="closeWizard"
            class="text-gray-400 hover:text-gray-600 dark:hover:text-gray-300"
          >
            <X class="h-6 w-6" />
          </button>
        </div>
        
        <!-- Progress Indicator -->
        <div class="mt-4">
          <div class="flex items-center justify-between mb-2">
            <div
              v-for="step in 4"
              :key="step"
              class="flex items-center"
              :class="{ 'flex-1': step < 4 }"
            >
              <div 
                class="flex items-center justify-center w-8 h-8 rounded-full text-sm font-medium"
                :class="getStepClass(step)"
              >
                <Check v-if="step < wizardStore.currentStep" class="h-4 w-4" />
                <span v-else>{{ step }}</span>
              </div>
              
              <div
                v-if="step < 4"
                class="flex-1 h-0.5 ml-2"
                :class="step < wizardStore.currentStep ? 'bg-primary-600' : 'bg-gray-200 dark:bg-dark-600'"
              />
            </div>
          </div>
          
          <div class="flex justify-between text-xs text-gray-500 dark:text-gray-400">
            <span>Script</span>
            <span>Settings</span>
            <span>Audio</span>
            <span>Review</span>
          </div>
        </div>
      </div>
      
      <!-- Content -->
      <div class="px-6 py-6 overflow-y-auto max-h-[60vh]">
        <component :is="currentStepComponent" />
      </div>
      
      <!-- Footer -->
      <div class="px-6 py-4 border-t border-gray-200 dark:border-dark-600 flex justify-between">
        <button
          v-if="wizardStore.currentStep > 1"
          @click="wizardStore.prevStep"
          class="btn-secondary"
        >
          <ChevronLeft class="h-4 w-4 mr-1" />
          Back
        </button>
        <div v-else></div>
        
        <div class="flex space-x-3">
          <button
            v-if="wizardStore.currentStep < 4"
            @click="wizardStore.nextStep"
            :disabled="!wizardStore.canProceedToNext"
            class="btn-primary"
          >
            Next
            <ChevronRight class="h-4 w-4 ml-1" />
          </button>
          
          <button
            v-if="wizardStore.currentStep === 4"
            @click="generateVideo"
            :disabled="generating"
            class="btn-primary"
          >
            <span v-if="!generating">Generate Video</span>
            <span v-else class="flex items-center">
              <Loader2 class="animate-spin -ml-1 mr-2 h-4 w-4" />
              Generating...
            </span>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { X, Check, ChevronLeft, ChevronRight, Loader2 } from 'lucide-vue-next'
import { useVideoWizardStore } from '@/stores/videoWizard'
import { useUserStore } from '@/stores/user'
import { useToast } from 'vue-toastification'
import api from '@/services/api'

// Step Components
import Step1Script from './wizard/Step1Script.vue'
import Step2Settings from './wizard/Step2Settings.vue'
import Step3Audio from './wizard/Step3Audio.vue'
import Step4Review from './wizard/Step4Review.vue'

const emit = defineEmits(['close', 'video-generated'])

const wizardStore = useVideoWizardStore()
const userStore = useUserStore()
const toast = useToast()

const generating = ref(false)

const stepComponents = {
  1: Step1Script,
  2: Step2Settings,
  3: Step3Audio,
  4: Step4Review
}

const currentStepComponent = computed(() => {
  return stepComponents[wizardStore.currentStep] || Step1Script
})

const getStepClass = (step) => {
  if (step < wizardStore.currentStep) {
    return 'bg-primary-600 text-white'
  } else if (step === wizardStore.currentStep) {
    return 'bg-primary-600 text-white'
  } else {
    return 'bg-gray-200 dark:bg-dark-600 text-gray-500 dark:text-gray-400'
  }
}

const closeWizard = () => {
  wizardStore.resetWizard()
  emit('close')
}

const generateVideo = async () => {
  if (!userStore.hasCredits) {
    toast.error('Insufficient credits')
    return
  }
  
  generating.value = true
  wizardStore.startProcessing()
  
  try {
    const wizardData = wizardStore.getWizardData()
    
    // Transform wizard data to backend API format (TaskVideoRequest)
    const finalScript = wizardData.script.mode === 'ai-generate' 
      ? wizardData.script.generatedScript 
      : wizardData.script.manualScript
    
    const apiData = {
      // Required field
      video_subject: wizardData.script.mode === 'ai-generate' 
        ? wizardData.script.subject 
        : 'Manual Script Input',
      
      // Video content
      video_script: finalScript,
      video_terms: wizardData.script.keywords,
      video_language: wizardData.script.language || 'en',
      
      // Video settings
      video_aspect: wizardData.videoSettings.aspectRatio,
      video_clip_duration: 5,
      video_count: 1,
      video_source: 'pexels',
      
      // Voice settings
      voice_name: wizardData.audioSettings.voice,
      voice_volume: wizardData.audioSettings.volume,
      voice_rate: wizardData.audioSettings.rate,
      
      // Subtitle settings
      subtitle_enabled: wizardData.audioSettings.enableSubtitles,
      subtitle_position: wizardData.audioSettings.subtitleSettings.position,
      text_fore_color: wizardData.audioSettings.subtitleSettings.fontColor,
      text_background_color: wizardData.audioSettings.subtitleSettings.backgroundColor,
      font_size: wizardData.audioSettings.subtitleSettings.fontSize,
      font_name: 'STHeitiMedium.ttc',
      stroke_color: '#000000',
      stroke_width: 1.5,
      
      // Background music
      bgm_type: 'random',
      bgm_volume: 0.2,
      
      // Processing settings
      n_threads: 2
    }
    
    const response = await api.post('/v1/videos', apiData)
    
    toast.success('Video generation started!')
    
    // Deduct credits
    userStore.deductCredits(1)
    
    // Close wizard and emit event
    emit('video-generated', response.data)
    closeWizard()
    
  } catch (error) {
    console.error('Video generation failed:', error)
    toast.error('Failed to generate video')
    wizardStore.completeProcessing()
  } finally {
    generating.value = false
  }
}
</script>

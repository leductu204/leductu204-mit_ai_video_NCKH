import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useVideoWizardStore = defineStore('videoWizard', () => {
  // Current step (1-4)
  const currentStep = ref(1)
  
  // Step 1: Script data
  const script = ref({
    mode: 'ai-generate', // 'ai-generate' or 'manual-input'
    subject: '',
    generatedScript: '',
    manualScript: '',
    keywords: '', // For advanced settings
    language: 'vi', // Default to Vietnamese
    minChars: 100,
    maxChars: 500
  })
  
  // Step 2: Video settings data
  const videoSettings = ref({
    source: 'ai-generated', // 'ai-generated' or 'upload'
    uploadedFile: null,
    aspectRatio: '16:9', // '16:9', '9:16', '1:1'
    duration: 60 // in seconds
  })
  
  // Step 3: Audio & subtitle settings
  const audioSettings = ref({
    voiceServer: 'gemini', // Default to Gemini server
    voice: 'gemini-neutral', // Default to first Gemini voice
    volume: 0.8,
    rate: 1.0,
    enableSubtitles: true,
    subtitleSettings: {
      fontSize: 16,
      fontColor: '#ffffff',
      backgroundColor: '#000000',
      position: 'bottom'
    }
  })
  
  // Processing state
  const isProcessing = ref(false)
  const processingProgress = ref(0)
  
  // Computed properties for validation
  const isStep1Valid = computed(() => {
    if (script.value.mode === 'ai-generate') {
      return script.value.subject.trim().length > 0 && script.value.generatedScript.trim().length > 0
    } else {
      return script.value.manualScript.trim().length > 0
    }
  })
  
  const isStep2Valid = computed(() => {
    if (videoSettings.value.source === 'upload') {
      return videoSettings.value.uploadedFile !== null
    }
    return true // AI-generated is always valid
  })
  
  const isStep3Valid = computed(() => {
    return audioSettings.value.voice && audioSettings.value.volume >= 0 && audioSettings.value.rate > 0
  })
  
  const canProceedToNext = computed(() => {
    switch (currentStep.value) {
      case 1: return isStep1Valid.value
      case 2: return isStep2Valid.value
      case 3: return isStep3Valid.value
      case 4: return true
      default: return false
    }
  })
  
  // Actions
  const nextStep = () => {
    if (currentStep.value < 4 && canProceedToNext.value) {
      currentStep.value++
    }
  }
  
  const prevStep = () => {
    if (currentStep.value > 1) {
      currentStep.value--
    }
  }
  
  const goToStep = (step) => {
    if (step >= 1 && step <= 4) {
      currentStep.value = step
    }
  }
  
  const resetWizard = () => {
    currentStep.value = 1
    script.value = {
      mode: 'ai-generate',
      subject: '',
      generatedScript: '',
      manualScript: '',
      keywords: '',
      language: 'vi',
      minChars: 100,
      maxChars: 500
    }
    videoSettings.value = {
      source: 'ai-generated',
      uploadedFile: null,
      aspectRatio: '16:9',
      duration: 60
    }
    audioSettings.value = {
      voiceServer: 'gemini',
      voice: 'gemini-neutral',
      volume: 0.8,
      rate: 1.0,
      enableSubtitles: true,
      subtitleSettings: {
        fontSize: 16,
        fontColor: '#ffffff',
        backgroundColor: '#000000',
        position: 'bottom'
      }
    }
    isProcessing.value = false
    processingProgress.value = 0
  }
  
  const updateScript = (data) => {
    script.value = { ...script.value, ...data }
  }
  
  const updateVideoSettings = (data) => {
    videoSettings.value = { ...videoSettings.value, ...data }
  }
  
  const updateAudioSettings = (data) => {
    audioSettings.value = { ...audioSettings.value, ...data }
  }
  
  const updateSubtitleSettings = (data) => {
    audioSettings.value.subtitleSettings = { ...audioSettings.value.subtitleSettings, ...data }
  }
  
  const startProcessing = () => {
    isProcessing.value = true
    processingProgress.value = 0
  }
  
  const updateProgress = (progress) => {
    processingProgress.value = Math.min(100, Math.max(0, progress))
  }
  
  const completeProcessing = () => {
    isProcessing.value = false
    processingProgress.value = 100
  }
  
  // Get complete wizard data for API submission
  const getWizardData = () => {
    return {
      script: script.value,
      videoSettings: videoSettings.value,
      audioSettings: audioSettings.value
    }
  }
  
  return {
    // State
    currentStep,
    script,
    videoSettings,
    audioSettings,
    isProcessing,
    processingProgress,
    
    // Computed
    isStep1Valid,
    isStep2Valid,
    isStep3Valid,
    canProceedToNext,
    
    // Actions
    nextStep,
    prevStep,
    goToStep,
    resetWizard,
    updateScript,
    updateVideoSettings,
    updateAudioSettings,
    updateSubtitleSettings,
    startProcessing,
    updateProgress,
    completeProcessing,
    getWizardData
  }
})

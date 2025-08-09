<template>
  <div class="space-y-6">
    <div>
      <h3 class="text-lg font-medium text-gray-900 dark:text-white mb-4">Audio & Subtitles</h3>
      <p class="text-sm text-gray-600 dark:text-gray-400 mb-6">
        Configure voice settings and subtitle preferences for your video.
      </p>
    </div>
    
    <!-- Voice Server Selection -->
    <div>
      <label for="voiceServer" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
        Voice Server *
      </label>
      <select
        id="voiceServer"
        v-model="wizardStore.audioSettings.voiceServer"
        class="input"
        @change="updateVoiceOptions"
      >
        <option v-for="server in voiceServers" :key="server.value" :value="server.value">
          {{ server.label }}
        </option>
      </select>
      <p class="mt-1 text-xs text-gray-500 dark:text-gray-400">
        Select the voice generation server
      </p>
    </div>

    <!-- Voice Selection -->
    <div>
      <label for="voice" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
        Voice *
      </label>
      <select
        id="voice"
        v-model="wizardStore.audioSettings.voice"
        class="input"
      >
        <option v-for="voice in currentVoiceOptions" :key="voice.value" :value="voice.value">
          {{ voice.label }} - {{ voice.description }}
        </option>
      </select>
      <p class="mt-1 text-xs text-gray-500 dark:text-gray-400">
        Preview voices by selecting them and playing a sample
      </p>
    </div>
    
    <!-- Voice Controls -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <!-- Volume -->
      <div>
        <label for="volume" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
          Volume: {{ Math.round(wizardStore.audioSettings.volume * 100) }}%
        </label>
        <input
          id="volume"
          v-model.number="wizardStore.audioSettings.volume"
          type="range"
          min="0"
          max="1"
          step="0.1"
          class="w-full h-2 bg-gray-200 dark:bg-dark-600 rounded-lg appearance-none cursor-pointer slider-thumb"
        />
        <div class="flex justify-between text-xs text-gray-500 dark:text-gray-400 mt-1">
          <span>0%</span>
          <span>50%</span>
          <span>100%</span>
        </div>
      </div>
      
      <!-- Speed/Rate -->
      <div>
        <label for="rate" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
          Speech Rate: {{ wizardStore.audioSettings.rate }}x
        </label>
        <input
          id="rate"
          v-model.number="wizardStore.audioSettings.rate"
          type="range"
          min="0.5"
          max="2.0"
          step="0.1"
          class="w-full h-2 bg-gray-200 dark:bg-dark-600 rounded-lg appearance-none cursor-pointer slider-thumb"
        />
        <div class="flex justify-between text-xs text-gray-500 dark:text-gray-400 mt-1">
          <span>0.5x</span>
          <span>1x</span>
          <span>2x</span>
        </div>
      </div>
    </div>
    
    <!-- Enable Subtitles -->
    <div>
      <label class="flex items-center">
        <input
          v-model="wizardStore.audioSettings.enableSubtitles"
          type="checkbox"
          class="text-primary-600 focus:ring-primary-500 rounded"
        />
        <span class="ml-3 text-sm font-medium text-gray-700 dark:text-gray-300">
          Enable Subtitles
        </span>
      </label>
      <p class="mt-1 text-xs text-gray-500 dark:text-gray-400 ml-6">
        Add subtitles to make your video more accessible
      </p>
    </div>
    
    <!-- Subtitle Settings (conditional) -->
    <div v-if="wizardStore.audioSettings.enableSubtitles" class="space-y-4 p-4 bg-gray-50 dark:bg-dark-700 rounded-lg">
      <h4 class="text-sm font-medium text-gray-900 dark:text-white">Subtitle Settings</h4>
      
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <!-- Font Size -->
        <div>
          <label for="fontSize" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            Font Size: {{ wizardStore.audioSettings.subtitleSettings.fontSize }}px
          </label>
          <input
            id="fontSize"
            v-model.number="wizardStore.audioSettings.subtitleSettings.fontSize"
            type="range"
            min="12"
            max="32"
            step="2"
            class="w-full h-2 bg-gray-200 dark:bg-dark-600 rounded-lg appearance-none cursor-pointer slider-thumb"
          />
          <div class="flex justify-between text-xs text-gray-500 dark:text-gray-400 mt-1">
            <span>12px</span>
            <span>22px</span>
            <span>32px</span>
          </div>
        </div>
        
        <!-- Position -->
        <div>
          <label for="position" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            Position
          </label>
          <select
            id="position"
            v-model="wizardStore.audioSettings.subtitleSettings.position"
            class="input"
          >
            <option value="bottom">Bottom</option>
            <option value="center">Center</option>
            <option value="top">Top</option>
          </select>
        </div>
      </div>
      
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <!-- Font Color -->
        <div>
          <label for="fontColor" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            Font Color
          </label>
          <div class="flex items-center space-x-3">
            <input
              id="fontColor"
              v-model="wizardStore.audioSettings.subtitleSettings.fontColor"
              type="color"
              class="w-12 h-10 rounded border border-gray-300 dark:border-dark-600 cursor-pointer"
            />
            <input
              v-model="wizardStore.audioSettings.subtitleSettings.fontColor"
              type="text"
              class="input flex-1"
              placeholder="#ffffff"
            />
          </div>
        </div>
        
        <!-- Background Color -->
        <div>
          <label for="backgroundColor" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            Background Color
          </label>
          <div class="flex items-center space-x-3">
            <input
              id="backgroundColor"
              v-model="wizardStore.audioSettings.subtitleSettings.backgroundColor"
              type="color"
              class="w-12 h-10 rounded border border-gray-300 dark:border-dark-600 cursor-pointer"
            />
            <input
              v-model="wizardStore.audioSettings.subtitleSettings.backgroundColor"
              type="text"
              class="input flex-1"
              placeholder="#000000"
            />
          </div>
        </div>
      </div>
      
      <!-- Subtitle Preview -->
      <div class="mt-4">
        <p class="text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
          Preview
        </p>
        <div class="bg-gray-800 rounded-lg p-4 min-h-[80px] flex items-center justify-center relative">
          <div 
            class="px-2 py-1 rounded"
            :style="{
              fontSize: wizardStore.audioSettings.subtitleSettings.fontSize + 'px',
              color: wizardStore.audioSettings.subtitleSettings.fontColor,
              backgroundColor: wizardStore.audioSettings.subtitleSettings.backgroundColor,
            }"
          >
            Sample subtitle text
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useVideoWizardStore } from '@/stores/videoWizard'
import axios from 'axios'

const wizardStore = useVideoWizardStore()
const allVoicesFromServer = ref([])
const loading = ref(false)

const voiceServers = [
  {
    value: 'gemini',
    label: 'Server 1 - Gemini'
  },
  {
    value: 'openai',
    label: 'Server 2 - OpenAI'
  },
  {
    value: 'openai-fm',
    label: 'Server 3 - OpenAI FM'
  }
]

// Fallback Voice arrays in case API call fails
const fallbackGeminiVoices = [
  { value: 'gemini-achernar-Unisex', label: 'Achernar', description: 'Unisex voice' },
  { value: 'gemini-achird-Unisex', label: 'Achird', description: 'Unisex voice' },
  { value: 'gemini-algenib-Unisex', label: 'Algenib', description: 'Unisex voice' },
  { value: 'gemini-algieba-Unisex', label: 'Algieba', description: 'Unisex voice' },
  { value: 'gemini-alnilam-Unisex', label: 'Alnilam', description: 'Unisex voice' },
  { value: 'gemini-aoede-Unisex', label: 'Aoede', description: 'Unisex voice' },
  { value: 'gemini-autonoe-Unisex', label: 'Autonoe', description: 'Unisex voice' },
  { value: 'gemini-callirrhoe-Unisex', label: 'Callirrhoe', description: 'Unisex voice' },
  { value: 'gemini-charon-Unisex', label: 'Charon', description: 'Unisex voice' },
  { value: 'gemini-despina-Unisex', label: 'Despina', description: 'Unisex voice' },
  { value: 'gemini-enceladus-Unisex', label: 'Enceladus', description: 'Unisex voice' },
  { value: 'gemini-erinome-Unisex', label: 'Erinome', description: 'Unisex voice' },
  { value: 'gemini-fenrir-Unisex', label: 'Fenrir', description: 'Unisex voice' },
  { value: 'gemini-gacrux-Unisex', label: 'Gacrux', description: 'Unisex voice' },
  { value: 'gemini-iapetus-Unisex', label: 'Iapetus', description: 'Unisex voice' },
  { value: 'gemini-kore-Unisex', label: 'Kore', description: 'Unisex voice' },
  { value: 'gemini-laomedeia-Unisex', label: 'Laomedeia', description: 'Unisex voice' },
  { value: 'gemini-leda-Unisex', label: 'Leda', description: 'Unisex voice' },
  { value: 'gemini-orus-Unisex', label: 'Orus', description: 'Unisex voice' },
  { value: 'gemini-puck-Unisex', label: 'Puck', description: 'Unisex voice' },
  { value: 'gemini-pulcherrima-Unisex', label: 'Pulcherrima', description: 'Unisex voice' },
  { value: 'gemini-rasalgethi-Unisex', label: 'Rasalgethi', description: 'Unisex voice' },
  { value: 'gemini-sadachbia-Unisex', label: 'Sadachbia', description: 'Unisex voice' },
  { value: 'gemini-sadaltager-Unisex', label: 'Sadaltager', description: 'Unisex voice' },
  { value: 'gemini-schedar-Unisex', label: 'Schedar', description: 'Unisex voice' },
  { value: 'gemini-sulafat-Unisex', label: 'Sulafat', description: 'Unisex voice' },
  { value: 'gemini-umbriel-Unisex', label: 'Umbriel', description: 'Unisex voice' },
  { value: 'gemini-vindemiatrix-Unisex', label: 'Vindemiatrix', description: 'Unisex voice' },
  { value: 'gemini-zephyr-Unisex', label: 'Zephyr', description: 'Unisex voice' },
  { value: 'gemini-zubenelgenubi-Unisex', label: 'Zubenelgenubi', description: 'Unisex voice' }
]

const fallbackOpenaiVoices = [
  { value: 'openai-alloy-Male', label: 'Alloy', description: 'Male voice' },
  { value: 'openai-echo-Male', label: 'Echo', description: 'Male voice' },
  { value: 'openai-fable-Female', label: 'Fable', description: 'Female voice' },
  { value: 'openai-onyx-Male', label: 'Onyx', description: 'Male voice' },
  { value: 'openai-nova-Female', label: 'Nova', description: 'Female voice' },
  { value: 'openai-shimmer-Female', label: 'Shimmer', description: 'Female voice' }
]

const fallbackOpenaiFmVoices = [
  { value: 'openai_fm-alloy-Unisex', label: 'FM Alloy', description: 'Unisex voice' },
  { value: 'openai_fm-ash-Unisex', label: 'FM Ash', description: 'Unisex voice' },
  { value: 'openai_fm-ballad-Unisex', label: 'FM Ballad', description: 'Unisex voice' },
  { value: 'openai_fm-coral-Unisex', label: 'FM Coral', description: 'Unisex voice' },
  { value: 'openai_fm-echo-Unisex', label: 'FM Echo', description: 'Unisex voice' },
  { value: 'openai_fm-fable-Unisex', label: 'FM Fable', description: 'Unisex voice' },
  { value: 'openai_fm-onyx-Unisex', label: 'FM Onyx', description: 'Unisex voice' },
  { value: 'openai_fm-nova-Unisex', label: 'FM Nova', description: 'Unisex voice' },
  { value: 'openai_fm-sage-Unisex', label: 'FM Sage', description: 'Unisex voice' },
  { value: 'openai_fm-shimmer-Unisex', label: 'FM Shimmer', description: 'Unisex voice' },
  { value: 'openai_fm-verse-Unisex', label: 'FM Verse', description: 'Unisex voice' }
]

const geminiVoices = ref(fallbackGeminiVoices)
const openaiVoices = ref(fallbackOpenaiVoices)
const openaiFmVoices = ref(fallbackOpenaiFmVoices)

// Load voices from server
const loadVoices = async () => {
  loading.value = true
  try {
    const response = await axios.get('/api/v1/voices')
    allVoicesFromServer.value = response.data.voices || []
    
    // Parse and organize voices by provider
    const geminiList = []
    const openaiList = []
    const openai_fmList = []
    
    allVoicesFromServer.value.forEach(voiceName => {
      if (voiceName.startsWith('gemini-')) {
        // Parse Gemini voice
        const parts = voiceName.split('-')
        if (parts.length >= 3) {
          const voiceId = parts[1] // e.g., "achernar"
          const gender = parts[2] || 'Unisex'
          geminiList.push({
            value: voiceName,
            label: voiceId.charAt(0).toUpperCase() + voiceId.slice(1),
            description: `${gender} voice`
          })
        }
      } else if (voiceName.startsWith('openai_fm-')) {
        // Parse OpenAI FM voice
        const parts = voiceName.replace('openai_fm-', '').split('-')
        if (parts.length >= 1) {
          const voiceId = parts[0] // e.g., "alloy"
          const gender = parts[1] || 'Unisex'
          openai_fmList.push({
            value: voiceName,
            label: `FM ${voiceId.charAt(0).toUpperCase() + voiceId.slice(1)}`,
            description: `${gender} voice`
          })
        }
      } else if (voiceName.startsWith('openai-')) {
        // Parse OpenAI voice
        const parts = voiceName.split('-')
        if (parts.length >= 3) {
          const voiceId = parts[1] // e.g., "alloy"
          const gender = parts[2] || 'Unisex'
          openaiList.push({
            value: voiceName,
            label: voiceId.charAt(0).toUpperCase() + voiceId.slice(1),
            description: `${gender} voice`
          })
        }
      }
    })
    
    geminiVoices.value = geminiList
    openaiVoices.value = openaiList
    openaiFmVoices.value = openai_fmList
    
  } catch (error) {
    console.error('Failed to load voices:', error)
    // Fallback to default voices if API fails
    geminiVoices.value = fallbackGeminiVoices
    openaiVoices.value = fallbackOpenaiVoices
    openaiFmVoices.value = fallbackOpenaiFmVoices
  } finally {
    loading.value = false
  }
}

const currentVoiceOptions = computed(() => {
  switch (wizardStore.audioSettings.voiceServer) {
    case 'gemini':
      return geminiVoices.value
    case 'openai':
      return openaiVoices.value
    case 'openai-fm':
      return openaiFmVoices.value
    default:
      return geminiVoices.value
  }
})

const updateVoiceOptions = () => {
  // Reset voice selection when server changes
  const firstVoice = currentVoiceOptions.value[0]
  if (firstVoice) {
    wizardStore.updateAudioSettings({ voice: firstVoice.value })
  }
}

// Load voices on component mount
onMounted(() => {
  loadVoices()
})
</script>

<style scoped>
.slider-thumb::-webkit-slider-thumb {
  appearance: none;
  height: 20px;
  width: 20px;
  border-radius: 50%;
  background: #2563eb;
  cursor: pointer;
  border: 2px solid #ffffff;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
}

.slider-thumb::-moz-range-thumb {
  height: 20px;
  width: 20px;
  border-radius: 50%;
  background: #2563eb;
  cursor: pointer;
  border: 2px solid #ffffff;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
}
</style>

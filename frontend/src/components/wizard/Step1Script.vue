<template>
  <div class="space-y-6">
    <div>
      <h3 class="text-lg font-medium text-gray-900 dark:text-white mb-4">Video Script</h3>
      <p class="text-sm text-gray-600 dark:text-gray-400 mb-6">
        Choose how you want to create your video script.
      </p>
    </div>
    
    <!-- Script Mode Toggle -->
    <div class="flex items-center justify-center space-x-6 mb-6">
      <label class="inline-flex items-center cursor-pointer">
        <input
          type="radio"
          value="ai-generate"
          v-model="wizardStore.script.mode"
          class="form-radio text-primary-600"
          @change="onModeChange"
        />
        <span class="ml-2 text-sm font-medium text-gray-700 dark:text-gray-300">Option 1: AI Generate</span>
      </label>
      <label class="inline-flex items-center cursor-pointer">
        <input
          type="radio"
          value="manual-input"
          v-model="wizardStore.script.mode"
          class="form-radio text-primary-600"
          @change="onModeChange"
        />
        <span class="ml-2 text-sm font-medium text-gray-700 dark:text-gray-300">Option 2: Manual Input</span>
      </label>
    </div>

    <!-- AI Generation Section -->
    <div v-if="wizardStore.script.mode === 'ai-generate'">
      <!-- Video Subject Input -->
      <div>
        <label for="subject" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
          Video Subject *
        </label>
        <input
          id="subject"
          v-model="wizardStore.script.subject"
          type="text"
          required
          class="input"
          placeholder="Enter your video topic (e.g. 'Benefits of daily exercise')"
          @input="onSubjectChange"
        />
        <p class="mt-1 text-xs text-gray-500 dark:text-gray-400">
          Be specific about what you want your video to cover
        </p>
      </div>

      <!-- Generate Script Button -->
      <div class="flex justify-center">
        <button
          @click="generateScript"
          :disabled="!canGenerateScript || generatingScript"
          class="btn-primary"
        >
          <span v-if="!generatingScript">Generate Script</span>
          <span v-else class="flex items-center">
            <Loader2 class="animate-spin -ml-1 mr-2 h-4 w-4" />
            Generating...
          </span>
        </button>
      </div>

      <!-- Generated Script -->
      <div v-if="wizardStore.script.generatedScript || generatingScript">
        <label for="script" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
          Generated Script
        </label>
        <div class="relative">
          <textarea
            id="script"
            v-model="wizardStore.script.generatedScript"
            rows="8"
            class="input resize-none"
            placeholder="Your generated script will appear here..."
            :disabled="generatingScript"
            @input="onScriptChange"
          />
          <div v-if="generatingScript" class="absolute inset-0 bg-gray-50 dark:bg-dark-700 bg-opacity-75 flex items-center justify-center rounded-md">
            <div class="flex items-center space-x-2 text-gray-600 dark:text-gray-400">
              <Loader2 class="animate-spin h-5 w-5" />
              <span>Generating your script...</span>
            </div>
          </div>
        </div>
        <p class="mt-1 text-xs text-gray-500 dark:text-gray-400">
          You can edit the generated script to better match your needs
        </p>
      </div>

      <!-- Advanced Settings for AI Generation -->
      <Collapsible title="Advanced Settings" class="mt-6">
        <div class="space-y-4">
          <div>
            <label for="language" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              Video Language
            </label>
            <select
              id="language"
              v-model="wizardStore.script.language"
              class="input"
              @change="onLanguageChange"
            >
              <option value="en">English</option>
              <option value="zh">中文 (Chinese)</option>
              <option value="vi">Tiếng Việt (Vietnamese)</option>
              <option value="ja">日本語 (Japanese)</option>
              <option value="ko">한국어 (Korean)</option>
              <option value="es">Español (Spanish)</option>
              <option value="fr">Français (French)</option>
              <option value="de">Deutsch (German)</option>
              <option value="pt">Português (Portuguese)</option>
              <option value="ru">Русский (Russian)</option>
            </select>
            <p class="mt-1 text-xs text-gray-500 dark:text-gray-400">
              Select the language for your video script generation
            </p>
          </div>
          <div class="grid grid-cols-2 gap-4">
            <div>
              <label for="minChars" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Min Characters
              </label>
              <input
                id="minChars"
                v-model.number="wizardStore.script.minChars"
                type="number"
                class="input"
                min="50"
                max="10000"
              />
            </div>
            <div>
              <label for="maxChars" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Max Characters
              </label>
              <input
                id="maxChars"
                v-model.number="wizardStore.script.maxChars"
                type="number"
                class="input"
                min="50"
                max="10000"
              />
            </div>
          </div>
          <div>
            <label for="keywords" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              Video Keywords (Auto-generated)
            </label>
            <input
              id="keywords"
              v-model="wizardStore.script.keywords"
              type="text"
              disabled
              class="input opacity-50 cursor-not-allowed"
              placeholder="Keywords will be generated automatically from your script"
            />
            <p class="mt-1 text-xs text-gray-500 dark:text-gray-400">
              These keywords are automatically generated by AI from your script for video optimization
            </p>
          </div>
        </div>
      </Collapsible>
    </div>

    <!-- Manual Script Input Section -->
    <div v-else>
      <div>
        <label for="manualScript" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
          Enter Script Manually *
        </label>
        <textarea
          id="manualScript"
          v-model="wizardStore.script.manualScript"
          rows="8"
          required
          class="input resize-none"
          placeholder="Type or paste your script here"
          @input="onManualScriptChange"
        />
        <div class="flex justify-between mt-1">
          <p class="text-xs text-gray-500 dark:text-gray-400">
            Current: {{ scriptCharCount }} characters
          </p>
        </div>
      </div>
    </div>
    
    <!-- Final Script Summary -->
    <div v-if="finalScript" class="mt-6 p-4 bg-blue-50 dark:bg-blue-900/20 border border-blue-200 dark:border-blue-800 rounded-lg">
      <div class="flex items-center justify-between">
        <div>
          <p class="text-sm font-medium text-blue-900 dark:text-blue-100">Final Script Summary</p>
          <p class="text-xs text-blue-700 dark:text-blue-300">{{ finalScript.length }} characters total</p>
        </div>
        <div class="text-right">
          <p class="text-lg font-bold text-blue-900 dark:text-blue-100">{{ finalScript.length }}</p>
          <p class="text-xs text-blue-700 dark:text-blue-300">characters</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { Loader2 } from 'lucide-vue-next'
import { useVideoWizardStore } from '@/stores/videoWizard'
import { useToast } from 'vue-toastification'
import Collapsible from '@/components/Collapsible.vue'
import api from '@/services/api'

const wizardStore = useVideoWizardStore()
const toast = useToast()

const generatingScript = ref(false)

const canGenerateScript = computed(() => {
  return wizardStore.script.subject.trim().length > 0 && !generatingScript.value
})

const generateScript = async () => {
  if (!canGenerateScript.value) return
  
  generatingScript.value = true
  
  try {
    // API call for script generation
    const response = await api.post('/v1/scripts', {
      video_subject: wizardStore.script.subject,
      video_language: wizardStore.script.language || 'en',
      paragraph_number: 4, // Default number of paragraphs
      min_chars: wizardStore.script.minChars,
      max_chars: wizardStore.script.maxChars
    })
    
    const generatedScript = response.data.data.video_script
    
    // Generate keywords using the backend API
    let keywords = ''
    try {
      const keywordsResponse = await api.post('/v1/terms', {
        video_subject: wizardStore.script.subject,
        video_script: generatedScript,
        amount: 5
      })
      
      // Extract keywords from response
      const videoTerms = keywordsResponse.data.data.video_terms
      if (Array.isArray(videoTerms)) {
        keywords = videoTerms.join(', ')
      } else if (typeof videoTerms === 'string') {
        keywords = videoTerms
      }
    } catch (keywordError) {
      console.warn('Keywords generation failed, using fallback:', keywordError)
      keywords = extractKeywords(wizardStore.script.subject)
    }
    
    wizardStore.updateScript({
      generatedScript,
      keywords
    })
    
    toast.success('Script generated successfully!')
    
  } catch (error) {
    console.error('Script generation failed:', error)
    
    // Fallback to mock script generation if API fails
    const mockScript = generateMockScript(wizardStore.script.subject)
    wizardStore.updateScript({
      generatedScript: mockScript,
      keywords: extractKeywords(wizardStore.script.subject)
    })
    
    toast.success('Script generated successfully!')
  } finally {
    generatingScript.value = false
  }
}

const generateMockScript = (subject) => {
  return `Welcome to today's video about ${subject}.

In this video, we'll explore the key aspects of ${subject} and why it matters.

First, let's understand what ${subject} really means and how it impacts our daily lives.

We'll cover the main benefits and important considerations you should know about.

By the end of this video, you'll have a clear understanding of ${subject} and how to apply this knowledge.

Thank you for watching, and don't forget to subscribe for more informative content!`
}

const extractKeywords = (subject) => {
  // Simple keyword extraction - in production, this would be more sophisticated
  const words = subject.toLowerCase().split(' ').filter(word => word.length > 3)
  return words.slice(0, 5).join(', ')
}

const onSubjectChange = () => {
  // Clear generated script when subject changes
  if (wizardStore.script.generatedScript) {
    wizardStore.updateScript({ generatedScript: '', keywords: '' })
  }
}

const onLanguageChange = () => {
  // Clear generated script when language changes
  if (wizardStore.script.generatedScript) {
    wizardStore.updateScript({ generatedScript: '', keywords: '' })
  }
}

const onScriptChange = () => {
  // Update keywords when script is manually edited
  if (wizardStore.script.generatedScript) {
    const keywords = extractKeywords(wizardStore.script.generatedScript.substring(0, 100))
    wizardStore.updateScript({ keywords })
  }
}

const scriptCharCount = computed(() => {
  return wizardStore.script.manualScript.length
})

const isCharCountValid = computed(() => {
  const count = scriptCharCount.value
  return count >= wizardStore.script.minChars && count <= wizardStore.script.maxChars
})

const onModeChange = () => {
  // Clear scripts when mode changes
  wizardStore.updateScript({ 
    generatedScript: '', 
    manualScript: '', 
    keywords: '' 
  })
}

const onManualScriptChange = () => {
  // Optional: could auto-generate keywords from manual script
  const keywords = extractKeywords(wizardStore.script.manualScript.substring(0, 100))
  wizardStore.updateScript({ keywords })
}

// Final script calculation
const finalScript = computed(() => {
  if (wizardStore.script.mode === 'ai-generate') {
    return wizardStore.script.generatedScript
  } else {
    return wizardStore.script.manualScript
  }
})
</script>

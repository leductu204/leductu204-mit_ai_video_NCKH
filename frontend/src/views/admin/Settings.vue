<template>
  <div class="p-8">
    <div class="mb-8">
      <h1 class="text-3xl font-bold text-gray-900 dark:text-white">System Settings</h1>
      <p class="mt-2 text-gray-600 dark:text-gray-400">
        Configure system-wide settings and API keys
      </p>
    </div>
    
    <div class="max-w-4xl">
      <!-- API Configuration -->
      <div class="card p-6 mb-6">
        <h2 class="text-xl font-semibold text-gray-900 dark:text-white mb-6">API Configuration</h2>
        
        <form @submit.prevent="saveSettings" class="space-y-6">
          <!-- LLM Provider -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                LLM Provider
              </label>
              <select v-model="apiSettings.llmProvider" class="input">
                <option value="gemini">Gemini</option>
                <option value="openai">OpenAI</option>
                <option value="claude">Claude</option>
              </select>
            </div>
            
            <div>
              <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Language
              </label>
              <select v-model="apiSettings.language" class="input">
                <option value="en">English</option>
                <option value="vi">Vietnamese</option>
                <option value="zh">Chinese</option>
                <option value="ja">Japanese</option>
              </select>
            </div>
          </div>
          
          <!-- API Keys -->
          <div class="space-y-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Gemini API Key
                <span class="text-red-500">*</span>
              </label>
              <div class="relative">
                <input
                  v-model="apiSettings.geminiApiKey"
                  :type="showGeminiKey ? 'text' : 'password'"
                  class="input pr-10"
                  placeholder="Enter Gemini API key"
                />
                <button
                  type="button"
                  @click="showGeminiKey = !showGeminiKey"
                  class="absolute inset-y-0 right-0 pr-3 flex items-center"
                >
                  <Eye v-if="!showGeminiKey" class="h-4 w-4 text-gray-400" />
                  <EyeOff v-else class="h-4 w-4 text-gray-400" />
                </button>
              </div>
            </div>
            
            <div>
              <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Pexels API Key
              </label>
              <div class="relative">
                <input
                  v-model="apiSettings.pexelsApiKey"
                  :type="showPexelsKey ? 'text' : 'password'"
                  class="input pr-10"
                  placeholder="Enter Pexels API key"
                />
                <button
                  type="button"
                  @click="showPexelsKey = !showPexelsKey"
                  class="absolute inset-y-0 right-0 pr-3 flex items-center"
                >
                  <Eye v-if="!showPexelsKey" class="h-4 w-4 text-gray-400" />
                  <EyeOff v-else class="h-4 w-4 text-gray-400" />
                </button>
              </div>
            </div>
            
            <div>
              <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Pixabay API Key
              </label>
              <div class="relative">
                <input
                  v-model="apiSettings.pixabayApiKey"
                  :type="showPixabayKey ? 'text' : 'password'"
                  class="input pr-10"
                  placeholder="Enter Pixabay API key"
                />
                <button
                  type="button"
                  @click="showPixabayKey = !showPixabayKey"
                  class="absolute inset-y-0 right-0 pr-3 flex items-center"
                >
                  <Eye v-if="!showPixabayKey" class="h-4 w-4 text-gray-400" />
                  <EyeOff v-else class="h-4 w-4 text-gray-400" />
                </button>
              </div>
            </div>
          </div>
          
          <!-- Model Configuration -->
          <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Base URL
              </label>
              <input
                v-model="apiSettings.baseUrl"
                type="url"
                class="input"
                placeholder="https://api.example.com"
              />
            </div>
            
            <div>
              <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                Model Name
              </label>
              <input
                v-model="apiSettings.modelName"
                type="text"
                class="input"
                placeholder="gemini-2.0-flash-exp"
              />
            </div>
          </div>
        </form>
      </div>
      
      <!-- FFMPEG Settings -->
      <div class="card p-6 mb-6">
        <h2 class="text-xl font-semibold text-gray-900 dark:text-white mb-6">FFMPEG Settings</h2>
        
        <div class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              FFMPEG Path
            </label>
            <input
              v-model="systemSettings.ffmpegPath"
              type="text"
              class="input"
              placeholder="Path to FFMPEG executable"
            />
          </div>
          
          <div>
            <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              FFMPEG RAM Limit (GB)
            </label>
            <input
              v-model.number="systemSettings.ffmpegRamLimit"
              type="number"
              min="1"
              max="32"
              class="input"
              placeholder="7.00"
            />
          </div>
        </div>
      </div>
      
      <!-- Credit Pricing Management -->
      <div class="card p-6 mb-6">
        <h2 class="text-xl font-semibold text-gray-900 dark:text-white mb-6">Credit Pricing</h2>
        <p class="text-sm text-gray-600 dark:text-gray-400 mb-4">
          Configure credit cost based on video script character count
        </p>
        
        <div class="overflow-x-auto">
          <table class="min-w-full divide-y divide-gray-200 dark:divide-dark-600">
            <thead class="bg-gray-50 dark:bg-dark-700">
              <tr>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">
                  From Characters
                </th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">
                  To Characters
                </th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">
                  Cost Credits
                </th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">
                  Actions
                </th>
              </tr>
            </thead>
            <tbody class="bg-white dark:bg-dark-800 divide-y divide-gray-200 dark:divide-dark-600">
              <tr v-for="(tier, index) in creditPricing" :key="index">
                <td class="px-6 py-4 whitespace-nowrap">
                  <input 
                    v-model.number="tier.from_chars" 
                    type="number" 
                    min="0"
                    class="input w-20" 
                    placeholder="0"
                  />
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <input 
                    v-model.number="tier.to_chars" 
                    type="number" 
                    min="0"
                    class="input w-20" 
                    placeholder="500"
                  />
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <input 
                    v-model.number="tier.cost_credits" 
                    type="number" 
                    min="0"
                    class="input w-20" 
                    placeholder="100"
                  />
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <button 
                    @click="removeTier(index)"
                    class="text-red-600 hover:text-red-900 dark:text-red-400 dark:hover:text-red-300"
                  >
                    Remove
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
        
        <div class="mt-4">
          <button 
            @click="addTier"
            class="btn-secondary"
          >
            <Plus class="h-4 w-4 mr-2" />
            Add Pricing Tier
          </button>
        </div>
      </div>
      
      <!-- System Settings -->
      <div class="card p-6 mb-6">
        <h2 class="text-xl font-semibold text-gray-900 dark:text-white mb-6">System Settings</h2>
        
        <div class="space-y-4">
          <div class="flex items-center justify-between">
            <div>
              <label class="text-sm font-medium text-gray-700 dark:text-gray-300">
                Hide Logs
              </label>
              <p class="text-xs text-gray-500 dark:text-gray-400">
                Hide detailed logs from users
              </p>
            </div>
            <button
              @click="systemSettings.hideLogs = !systemSettings.hideLogs"
              :class="systemSettings.hideLogs ? 'bg-primary-600' : 'bg-gray-200 dark:bg-dark-600'"
              class="relative inline-flex h-6 w-11 items-center rounded-full transition-colors"
            >
              <span
                :class="systemSettings.hideLogs ? 'translate-x-6' : 'translate-x-1'"
                class="inline-block h-4 w-4 transform rounded-full bg-white transition-transform"
              />
            </button>
          </div>
          
          <div>
            <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              Default Credits for New Users
            </label>
            <input
              v-model.number="systemSettings.defaultCredits"
              type="number"
              min="0"
              class="input"
              placeholder="10"
            />
          </div>
        </div>
      </div>
      
      <!-- Save Button -->
      <div class="flex justify-end">
        <button
          @click="saveSettings"
          :disabled="saving"
          class="btn-primary"
        >
          <span v-if="!saving">Save Settings</span>
          <span v-else class="flex items-center">
            <Loader2 class="animate-spin -ml-1 mr-2 h-4 w-4" />
            Saving...
          </span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Eye, EyeOff, Loader2, Plus } from 'lucide-vue-next'
import { useToast } from 'vue-toastification'
import api from '@/services/api'

const toast = useToast()

const saving = ref(false)
const showGeminiKey = ref(false)
const showPexelsKey = ref(false)
const showPixabayKey = ref(false)

// Credit Pricing
const creditPricing = ref([])

// API Configuration
const apiSettings = ref({
  llmProvider: 'gemini',
  language: 'en',
  geminiApiKey: '',
  pexelsApiKey: '',
  pixabayApiKey: '',
  baseUrl: '',
  modelName: 'gemini-2.0-flash-exp'
})

// System Configuration
const systemSettings = ref({
  siteName: 'MoneyPrinter Turbo',
  maxVideoLength: 300,
  defaultCredits: 100,
  maintenanceMode: false,
  hideLogs: false,
  ffmpegPath: '',
  ffmpegRamLimit: 7.0,
  maxConcurrentTasks: 5,
  hideConfig: false
})
const loadSettings = async () => {
  try {
    // Load API configuration
    const apiResponse = await api.get('/admin/api-config')
    apiSettings.value = {
      llmProvider: apiResponse.data.llm_provider,
      language: apiResponse.data.language,
      geminiApiKey: apiResponse.data.gemini_api_key,
      pexelsApiKey: apiResponse.data.pexels_api_key,
      pixabayApiKey: apiResponse.data.pixabay_api_key,
      baseUrl: apiResponse.data.base_url,
      modelName: apiResponse.data.model_name
    }
    
    // Load system settings
    const systemResponse = await api.get('/admin/settings')
    systemSettings.value = {
      siteName: systemResponse.data.site_name,
      maxVideoLength: systemResponse.data.max_video_length,
      defaultCredits: systemResponse.data.default_credits,
      maintenanceMode: systemResponse.data.maintenance_mode,
      hideLogs: systemResponse.data.hide_logs,
      ffmpegPath: systemResponse.data.ffmpeg_path,
      ffmpegRamLimit: systemResponse.data.ffmpeg_ram_limit,
      maxConcurrentTasks: systemResponse.data.max_concurrent_tasks,
      hideConfig: systemResponse.data.hide_config
    }
    
    // Load credit pricing
    const pricingResponse = await api.get('/admin/credit-pricing')
    creditPricing.value = pricingResponse.data
  } catch (error) {
    console.error('Failed to load settings:', error)
    toast.error('Failed to load settings')
  }
}

const saveSettings = async () => {
  saving.value = true
  try {
    // Save API configuration
    const apiPayload = {
      llm_provider: apiSettings.value.llmProvider,
      language: apiSettings.value.language,
      gemini_api_key: apiSettings.value.geminiApiKey,
      pexels_api_key: apiSettings.value.pexelsApiKey,
      pixabay_api_key: apiSettings.value.pixabayApiKey,
      base_url: apiSettings.value.baseUrl,
      model_name: apiSettings.value.modelName
    }
    await api.put('/admin/api-config', apiPayload)
    
    // Save system settings
    const systemPayload = {
      site_name: systemSettings.value.siteName,
      max_video_length: systemSettings.value.maxVideoLength,
      default_credits: systemSettings.value.defaultCredits,
      maintenance_mode: systemSettings.value.maintenanceMode,
      hide_logs: systemSettings.value.hideLogs,
      ffmpeg_path: systemSettings.value.ffmpegPath,
      ffmpeg_ram_limit: systemSettings.value.ffmpegRamLimit,
      max_concurrent_tasks: systemSettings.value.maxConcurrentTasks,
      hide_config: systemSettings.value.hideConfig
    }
    await api.put('/admin/settings', systemPayload)
    
    // Save credit pricing
    await api.put('/admin/credit-pricing', creditPricing.value)
    
    toast.success('Settings and credit pricing saved successfully!')
  } catch (error) {
    console.error('Failed to save settings:', error)
    toast.error('Failed to save settings')
  } finally {
    saving.value = false
  }
}

const addTier = () => {
  creditPricing.value.push({ 
    from_chars: 0, 
    to_chars: 500, 
    cost_credits: 100 
  })
}

const removeTier = (index) => {
  creditPricing.value.splice(index, 1)
}

onMounted(() => {
  loadSettings()
})
</script>

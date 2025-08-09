<template>
  <div class="space-y-6">
    <div>
      <h3 class="text-lg font-medium text-gray-900 dark:text-white mb-4">Video Settings</h3>
      <p class="text-sm text-gray-600 dark:text-gray-400 mb-6">
        Configure how your video will look and feel.
      </p>
    </div>
    
    <!-- Video Source -->
    <div>
      <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-3">
        Video Source *
      </label>
      <div class="space-y-3">
        <label class="flex items-center">
          <input
            v-model="wizardStore.videoSettings.source"
            type="radio"
            value="ai-generated"
            class="text-primary-600 focus:ring-primary-500"
          />
          <span class="ml-3 text-sm text-gray-700 dark:text-gray-300">
            AI-Generated Visuals
          </span>
        </label>
        <label class="flex items-center">
          <input
            v-model="wizardStore.videoSettings.source"
            type="radio"
            value="upload"
            class="text-primary-600 focus:ring-primary-500"
          />
          <span class="ml-3 text-sm text-gray-700 dark:text-gray-300">
            Upload My Own Video/Images
          </span>
        </label>
      </div>
    </div>
    
    <!-- File Upload (conditional) -->
    <div v-if="wizardStore.videoSettings.source === 'upload'" class="space-y-4">
      <div>
        <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
          Upload Files
        </label>
        <div
          @drop="handleFileDrop"
          @dragover.prevent
          @dragenter.prevent
          class="border-2 border-dashed border-gray-300 dark:border-dark-600 rounded-lg p-6 text-center hover:border-primary-400 transition-colors"
          :class="{ 'border-primary-400 bg-primary-50 dark:bg-primary-900/20': dragOver }"
        >
          <Upload class="h-8 w-8 text-gray-400 mx-auto mb-2" />
          <p class="text-sm text-gray-600 dark:text-gray-400">
            Drop files here or 
            <button
              @click="$refs.fileInput.click()"
              class="text-primary-600 hover:text-primary-700 dark:text-primary-400"
            >
              browse
            </button>
          </p>
          <p class="text-xs text-gray-500 dark:text-gray-400 mt-1">
            Supports: MP4, MOV, JPG, PNG (Max 100MB)
          </p>
          <input
            ref="fileInput"
            type="file"
            multiple
            accept="video/*,image/*"
            class="hidden"
            @change="handleFileSelect"
          />
        </div>
        
        <!-- Uploaded Files Preview -->
        <div v-if="uploadedFiles.length > 0" class="mt-4 space-y-2">
          <div
            v-for="(file, index) in uploadedFiles"
            :key="index"
            class="flex items-center justify-between p-3 bg-gray-50 dark:bg-dark-700 rounded-lg"
          >
            <div class="flex items-center space-x-3">
              <FileVideo v-if="file.type.startsWith('video')" class="h-5 w-5 text-blue-500" />
              <FileImage v-else class="h-5 w-5 text-green-500" />
              <div>
                <p class="text-sm font-medium text-gray-900 dark:text-white">{{ file.name }}</p>
                <p class="text-xs text-gray-500 dark:text-gray-400">{{ formatFileSize(file.size) }}</p>
              </div>
            </div>
            <button
              @click="removeFile(index)"
              class="text-red-500 hover:text-red-700"
            >
              <X class="h-4 w-4" />
            </button>
          </div>
        </div>
      </div>
    </div>
    
    <!-- Aspect Ratio -->
    <div>
      <label class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-3">
        Aspect Ratio *
      </label>
      <div class="grid grid-cols-2 gap-4">
        <button
          v-for="ratio in aspectRatios"
          :key="ratio.value"
          @click="wizardStore.updateVideoSettings({ aspectRatio: ratio.value })"
          class="flex flex-col items-center p-4 border-2 rounded-lg transition-all hover:border-primary-300 dark:hover:border-primary-700"
          :class="wizardStore.videoSettings.aspectRatio === ratio.value 
            ? 'border-primary-500 bg-primary-50 dark:bg-primary-900/20' 
            : 'border-gray-200 dark:border-dark-600'"
        >
          <component :is="ratio.icon" class="h-8 w-8 mb-2" :class="wizardStore.videoSettings.aspectRatio === ratio.value 
            ? 'text-primary-600' 
            : 'text-gray-400'" />
          <span class="text-sm font-medium" :class="wizardStore.videoSettings.aspectRatio === ratio.value 
            ? 'text-primary-600' 
            : 'text-gray-700 dark:text-gray-300'">
            {{ ratio.label }}
          </span>
          <span class="text-xs text-gray-500 dark:text-gray-400">{{ ratio.description }}</span>
        </button>
      </div>
    </div>
    
    <!-- Video Language -->
    <div>
      <label for="language" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
        Video Language
      </label>
      <select
        id="language"
        v-model="wizardStore.script.language"
        class="input"
      >
        <option v-for="lang in availableLanguages" :key="lang.value" :value="lang.value">
          {{ lang.label }}
        </option>
      </select>
      <p class="mt-1 text-xs text-gray-500 dark:text-gray-400">
        Select the language for your video script generation
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { Upload, FileVideo, FileImage, X, Monitor, Smartphone, Square } from 'lucide-vue-next'
import { useVideoWizardStore } from '@/stores/videoWizard'
import { useToast } from 'vue-toastification'

const wizardStore = useVideoWizardStore()
const toast = useToast()

const dragOver = ref(false)
const uploadedFiles = ref([])

const aspectRatios = [
  {
    value: '16:9',
    label: '16:9',
    description: 'Landscape',
    icon: Monitor
  },
  {
    value: '9:16',
    label: '9:16', 
    description: 'Portrait',
    icon: Smartphone
  }
]

const availableLanguages = [
  { value: 'vi', label: 'Tiếng Việt (Vietnamese)' },
  { value: 'en', label: 'English' },
  { value: 'zh', label: '中文 (Chinese)' },
  { value: 'ja', label: '日本語 (Japanese)' },
  { value: 'ko', label: '한국어 (Korean)' },
  { value: 'es', label: 'Español (Spanish)' },
  { value: 'fr', label: 'Français (French)' },
  { value: 'de', label: 'Deutsch (German)' },
  { value: 'it', label: 'Italiano (Italian)' },
  { value: 'pt', label: 'Português (Portuguese)' },
  { value: 'ru', label: 'Русский (Russian)' },
  { value: 'ar', label: 'العربية (Arabic)' },
  { value: 'hi', label: 'हिन्दी (Hindi)' },
  { value: 'th', label: 'ไทย (Thai)' }
]

const handleFileDrop = (e) => {
  e.preventDefault()
  dragOver.value = false
  
  const files = Array.from(e.dataTransfer.files)
  addFiles(files)
}

const handleFileSelect = (e) => {
  const files = Array.from(e.target.files)
  addFiles(files)
}

const addFiles = (files) => {
  const validFiles = files.filter(file => {
    const isValidType = file.type.startsWith('video/') || file.type.startsWith('image/')
    const isValidSize = file.size <= 100 * 1024 * 1024 // 100MB
    
    if (!isValidType) {
      toast.error(`${file.name} is not a supported file type`)
      return false
    }
    
    if (!isValidSize) {
      toast.error(`${file.name} is too large (max 100MB)`)
      return false
    }
    
    return true
  })
  
  uploadedFiles.value.push(...validFiles)
  wizardStore.updateVideoSettings({ uploadedFile: uploadedFiles.value })
  
  if (validFiles.length > 0) {
    toast.success(`${validFiles.length} file(s) uploaded successfully`)
  }
}

const removeFile = (index) => {
  uploadedFiles.value.splice(index, 1)
  wizardStore.updateVideoSettings({ uploadedFile: uploadedFiles.value.length > 0 ? uploadedFiles.value : null })
}

const formatFileSize = (bytes) => {
  const sizes = ['Bytes', 'KB', 'MB', 'GB']
  if (bytes === 0) return '0 Bytes'
  
  const i = Math.floor(Math.log(bytes) / Math.log(1024))
  return Math.round(bytes / Math.pow(1024, i) * 100) / 100 + ' ' + sizes[i]
}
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

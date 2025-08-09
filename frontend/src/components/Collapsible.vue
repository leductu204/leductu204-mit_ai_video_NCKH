<template>
  <div class="border border-gray-200 dark:border-dark-600 rounded-lg">
    <button
      @click="toggleOpen"
      class="w-full px-4 py-3 flex items-center justify-between bg-gray-50 dark:bg-dark-700 hover:bg-gray-100 dark:hover:bg-dark-600 transition-colors rounded-t-lg"
      :class="{ 'rounded-b-lg': !isOpen }"
    >
      <span class="text-sm font-medium text-gray-700 dark:text-gray-300">{{ title }}</span>
      <ChevronDown 
        class="h-4 w-4 text-gray-500 dark:text-gray-400 transition-transform duration-200"
        :class="{ 'rotate-180': isOpen }"
      />
    </button>
    
    <div 
      v-if="isOpen"
      class="px-4 py-3 border-t border-gray-200 dark:border-dark-600 bg-white dark:bg-dark-800 rounded-b-lg"
    >
      <slot />
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { ChevronDown } from 'lucide-vue-next'

defineProps({
  title: {
    type: String,
    required: true
  },
  defaultOpen: {
    type: Boolean,
    default: false
  }
})

const isOpen = ref(false)

const toggleOpen = () => {
  isOpen.value = !isOpen.value
}
</script>

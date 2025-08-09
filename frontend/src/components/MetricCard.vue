<template>
  <div class="card p-6">
    <div class="flex items-center">
      <div class="p-2 rounded-lg" :class="iconBackgroundClass">
        <component :is="icon" class="h-6 w-6" :class="iconColorClass" />
      </div>
      <div class="ml-4 flex-1">
        <p class="text-sm font-medium text-gray-600 dark:text-gray-400">{{ title }}</p>
        <p class="text-2xl font-bold text-gray-900 dark:text-white">{{ value }}</p>
        <p v-if="subText" class="text-xs text-gray-500 dark:text-gray-400 mt-1">{{ subText }}</p>
      </div>
    </div>
    <div v-if="actionLink" class="mt-4">
      <button 
        @click="$emit('action')"
        class="text-sm text-primary-600 hover:text-primary-700 dark:text-primary-400 font-medium"
      >
        {{ actionLink }}
      </button>
    </div>
  </div>
</template>

<script setup>
const props = defineProps({
  title: {
    type: String,
    required: true
  },
  value: {
    type: [String, Number],
    required: true
  },
  subText: {
    type: String,
    default: ''
  },
  icon: {
    type: Object,
    required: true
  },
  iconColor: {
    type: String,
    default: 'primary'
  },
  actionLink: {
    type: String,
    default: ''
  }
})

defineEmits(['action'])

const iconColorClasses = {
  primary: 'text-primary-600 dark:text-primary-400',
  green: 'text-green-600 dark:text-green-400',
  orange: 'text-orange-600 dark:text-orange-400',
  red: 'text-red-600 dark:text-red-400',
  blue: 'text-blue-600 dark:text-blue-400'
}

const iconBackgroundClasses = {
  primary: 'bg-primary-100 dark:bg-primary-900',
  green: 'bg-green-100 dark:bg-green-900',
  orange: 'bg-orange-100 dark:bg-orange-900',
  red: 'bg-red-100 dark:bg-red-900',
  blue: 'bg-blue-100 dark:bg-blue-900'
}

const iconColorClass = iconColorClasses[props.iconColor] || iconColorClasses.primary
const iconBackgroundClass = iconBackgroundClasses[props.iconColor] || iconBackgroundClasses.primary
</script>

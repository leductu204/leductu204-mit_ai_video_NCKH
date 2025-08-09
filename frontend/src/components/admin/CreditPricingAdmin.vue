<template>
  <div class="space-y-6">
    <div class="flex items-center justify-between">
      <div>
        <h2 class="text-2xl font-bold text-gray-900 dark:text-white">Credit Pricing Management</h2>
        <p class="text-sm text-gray-600 dark:text-gray-400">Manage credit costs based on script character count</p>
      </div>
      <button
        @click="showAddModal = true"
        class="btn-primary"
      >
        <Plus class="h-4 w-4 mr-2" />
        Add Pricing Tier
      </button>
    </div>

    <!-- Pricing Tiers Table -->
    <div class="card overflow-hidden">
      <div class="px-6 py-4 border-b border-gray-200 dark:border-dark-600">
        <h3 class="text-lg font-medium text-gray-900 dark:text-white">Current Pricing Tiers</h3>
      </div>
      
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
                Cost (Credits)
              </th>
              <th class="px-6 py-3 text-right text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider">
                Actions
              </th>
            </tr>
          </thead>
          <tbody class="bg-white dark:bg-dark-800 divide-y divide-gray-200 dark:divide-dark-600">
            <tr v-for="tier in pricingTiers" :key="tier.id">
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900 dark:text-white">
                {{ tier.from_chars }}
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900 dark:text-white">
                {{ tier.to_chars }}
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900 dark:text-white">
                {{ tier.cost_credits }}
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-right text-sm font-medium space-x-2">
                <button
                  @click="editTier(tier)"
                  class="text-indigo-600 hover:text-indigo-900 dark:text-indigo-400 dark:hover:text-indigo-300"
                >
                  <Edit class="h-4 w-4" />
                </button>
                <button
                  @click="deleteTier(tier)"
                  class="text-red-600 hover:text-red-900 dark:text-red-400 dark:hover:text-red-300"
                >
                  <Trash2 class="h-4 w-4" />
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div v-if="pricingTiers.length === 0" class="px-6 py-12 text-center">
        <p class="text-gray-500 dark:text-gray-400">No pricing tiers configured</p>
      </div>
    </div>

    <!-- Add/Edit Modal -->
    <div v-if="showAddModal || showEditModal" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div class="bg-white dark:bg-dark-800 rounded-lg shadow-xl w-full max-w-md mx-4">
        <div class="px-6 py-4 border-b border-gray-200 dark:border-dark-600">
          <h3 class="text-lg font-medium text-gray-900 dark:text-white">
            {{ showEditModal ? 'Edit Pricing Tier' : 'Add Pricing Tier' }}
          </h3>
        </div>
        
        <form @submit.prevent="saveTier" class="px-6 py-4 space-y-4">
          <div>
            <label for="fromChars" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              From Characters
            </label>
            <input
              id="fromChars"
              v-model.number="formData.from_chars"
              type="number"
              required
              min="0"
              class="input"
            />
          </div>
          
          <div>
            <label for="toChars" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              To Characters
            </label>
            <input
              id="toChars"
              v-model.number="formData.to_chars"
              type="number"
              required
              min="0"
              class="input"
            />
          </div>
          
          <div>
            <label for="costCredits" class="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              Cost (Credits)
            </label>
            <input
              id="costCredits"
              v-model.number="formData.cost_credits"
              type="number"
              required
              min="0"
              class="input"
            />
          </div>
          
          <div class="flex justify-end space-x-3 pt-4">
            <button
              type="button"
              @click="closeModal"
              class="btn-secondary"
            >
              Cancel
            </button>
            <button
              type="submit"
              :disabled="saving"
              class="btn-primary"
            >
              <span v-if="!saving">{{ showEditModal ? 'Update' : 'Add' }}</span>
              <span v-else class="flex items-center">
                <Loader2 class="animate-spin -ml-1 mr-2 h-4 w-4" />
                Saving...
              </span>
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Plus, Edit, Trash2, Loader2 } from 'lucide-vue-next'
import { useToast } from 'vue-toastification'
import api from '@/services/api'

const toast = useToast()

const pricingTiers = ref([])
const showAddModal = ref(false)
const showEditModal = ref(false)
const saving = ref(false)
const editingTier = ref(null)

const formData = ref({
  from_chars: 0,
  to_chars: 500,
  cost_credits: 100
})

const fetchPricingTiers = async () => {
  try {
    const response = await api.get('/v1/admin/credit-pricing')
    pricingTiers.value = response.data.data
  } catch (error) {
    console.error('Failed to fetch pricing tiers:', error)
    toast.error('Failed to load pricing tiers')
  }
}

const saveTier = async () => {
  if (formData.value.from_chars >= formData.value.to_chars) {
    toast.error('From characters must be less than to characters')
    return
  }

  saving.value = true
  try {
    if (showEditModal.value && editingTier.value) {
      await api.put(`/v1/admin/credit-pricing/${editingTier.value.id}`, formData.value)
      toast.success('Pricing tier updated successfully')
    } else {
      await api.post('/v1/admin/credit-pricing', formData.value)
      toast.success('Pricing tier added successfully')
    }
    
    await fetchPricingTiers()
    closeModal()
  } catch (error) {
    console.error('Failed to save pricing tier:', error)
    const message = error.response?.data?.detail || 'Failed to save pricing tier'
    toast.error(message)
  } finally {
    saving.value = false
  }
}

const editTier = (tier) => {
  editingTier.value = tier
  formData.value = {
    from_chars: tier.from_chars,
    to_chars: tier.to_chars,
    cost_credits: tier.cost_credits
  }
  showEditModal.value = true
}

const deleteTier = async (tier) => {
  if (!confirm('Are you sure you want to delete this pricing tier?')) {
    return
  }

  try {
    await api.delete(`/v1/admin/credit-pricing/${tier.id}`)
    toast.success('Pricing tier deleted successfully')
    await fetchPricingTiers()
  } catch (error) {
    console.error('Failed to delete pricing tier:', error)
    toast.error('Failed to delete pricing tier')
  }
}

const closeModal = () => {
  showAddModal.value = false
  showEditModal.value = false
  editingTier.value = null
  formData.value = {
    from_chars: 0,
    to_chars: 500,
    cost_credits: 100
  }
}

onMounted(() => {
  fetchPricingTiers()
})
</script>

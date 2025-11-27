<script setup>
import { ref } from 'vue'
import axios from 'axios'

const emit = defineEmits(['success'])
const file = ref(null)
const loading = ref(false)
const error = ref(null)

const handleFileChange = (event) => {
  file.value = event.target.files[0]
  error.value = null
}

const uploadFile = async () => {
  if (!file.value) return

  loading.value = true
  error.value = null

  const formData = new FormData()
  formData.append('file', file.value)

  try {
    // 1. Upload
    const uploadRes = await axios.post('http://localhost:8000/api/upload/', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    
    const logId = uploadRes.data.id

    // 2. Predict
    const predictRes = await axios.post(`http://localhost:8000/api/predict/${logId}/`)
    
    emit('success', predictRes.data)
  } catch (err) {
    console.error(err)
    error.value = "An error occurred during processing."
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="flex flex-col items-center justify-center border-2 border-dashed border-gray-700 rounded-xl p-12 hover:border-accent transition-colors">
    <input 
      type="file" 
      @change="handleFileChange" 
      accept=".log"
      class="hidden" 
      id="file-upload"
    />
    <label 
      for="file-upload" 
      class="cursor-pointer flex flex-col items-center space-y-4"
    >
      <div class="w-16 h-16 bg-gray-800 rounded-full flex items-center justify-center text-accent">
        <svg xmlns="http://www.w3.org/2000/svg" class="h-8 w-8" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
        </svg>
      </div>
      <span class="text-lg font-medium text-gray-300">
        {{ file ? file.name : 'Click to upload .log file' }}
      </span>
    </label>

    <button 
      v-if="file"
      @click="uploadFile"
      :disabled="loading"
      class="mt-8 px-8 py-3 bg-accent text-primary font-bold rounded-full hover:bg-white transition-all transform hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed"
    >
      {{ loading ? 'Processing...' : 'Analyze Activity' }}
    </button>

    <p v-if="error" class="mt-4 text-red-400">{{ error }}</p>
  </div>
</template>

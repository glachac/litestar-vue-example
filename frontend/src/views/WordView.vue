<script setup lang="ts">
import { shallowRef } from 'vue'

const word = shallowRef<string | null>(null)
const loading = shallowRef(false)
const error = shallowRef<string | null>(null)

async function fetchWord() {
  loading.value = true
  error.value = null
  word.value = null
  try {
    const res = await fetch('/api/word')
    if (!res.ok) throw new Error(`HTTP ${res.status}`)
    const data = await res.json()
    word.value = data.word
  } catch (e) {
    error.value = e instanceof Error ? e.message : 'Failed to fetch word'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="card bg-base-100 shadow-xl max-w-lg mx-auto">
    <div class="card-body">
      <h2 class="card-title text-primary">Random Word Generator</h2>
      <p>Click the button to fetch a random word from the backend.</p>

      <button
        class="btn btn-primary mt-4"
        :class="{ 'btn-disabled': loading }"
        @click="fetchWord"
      >
        <span v-if="loading" class="loading loading-spinner"></span>
        {{ loading ? 'Loading...' : 'Get a word' }}
      </button>

      <div v-if="word" class="alert alert-success mt-4">
        <span>Random word: <strong>{{ word }}</strong></span>
      </div>

      <div v-else-if="error" class="alert alert-error mt-4">
        <span>{{ error }}</span>
      </div>

      <div v-else class="alert alert-info mt-4">
        Click the button to get a word.
      </div>
    </div>
  </div>
</template>

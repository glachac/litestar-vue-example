<script setup lang="ts">
import { ref, shallowRef } from 'vue'

const word = shallowRef('')
const result = ref<{ word: string; status: string } | null>(null)
const loading = shallowRef(false)
const error = shallowRef<string | null>(null)

async function submitWord() {
  if (!word.value.trim()) return
  loading.value = true
  error.value = null
  result.value = null
  try {
    const res = await fetch('/api/submit-word', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ word: word.value }),
    })
    if (!res.ok) throw new Error(`HTTP ${res.status}`)
    const data = await res.json()
    result.value = data
  } catch (e) {
    error.value = e instanceof Error ? e.message : 'Failed to submit word'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="card bg-base-100 shadow-xl max-w-lg mx-auto">
    <div class="card-body">
      <h2 class="card-title text-accent">Submit a Word</h2>
      <p>Send a word to the server using a JSON POST request.</p>

      <form class="mt-4 space-y-4" @submit.prevent="submitWord">
        <input
          v-model="word"
          type="text"
          placeholder="Enter a word"
          class="input input-bordered w-full"
          required
        />
        <button
          type="submit"
          class="btn btn-accent w-full"
          :class="{ 'btn-disabled': loading || !word.trim() }"
        >
          <span v-if="loading" class="loading loading-spinner"></span>
          {{ loading ? 'Submitting...' : 'Submit' }}
        </button>
      </form>

      <div v-if="result" class="alert alert-success mt-4">
        <span>
          You submitted: <strong>{{ result.word }}</strong>
          <span class="ml-2 badge badge-outline">{{ result.status }}</span>
        </span>
      </div>

      <div v-else-if="error" class="alert alert-error mt-4">
        <span>{{ error }}</span>
      </div>
    </div>
  </div>
</template>

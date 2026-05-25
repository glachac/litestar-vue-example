<script setup lang="ts">
import { ref, shallowRef } from 'vue'

interface Todo {
  userId: number
  id: number
  title: string
  completed: boolean
}

const todo = ref<Todo | null>(null)
const todoId = shallowRef(1)
const loading = shallowRef(false)
const error = shallowRef<string | null>(null)

async function fetchTodo() {
  loading.value = true
  error.value = null
  todo.value = null
  try {
    const res = await fetch(`/api/todo/${todoId.value}`)
    if (!res.ok) throw new Error(`HTTP ${res.status}`)
    const data = await res.json()
    todo.value = data
  } catch (e) {
    error.value = e instanceof Error ? e.message : 'Failed to fetch todo'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="card bg-base-100 shadow-xl max-w-lg mx-auto">
    <div class="card-body">
      <h2 class="card-title text-secondary">External API Example</h2>
      <p>Fetch a TODO item from JSONPlaceholder via the backend.</p>

      <div class="form-control mt-4">
        <label class="label">
          <span class="label-text">Todo ID</span>
        </label>
        <input
          v-model.number="todoId"
          type="number"
          min="1"
          max="200"
          class="input input-bordered w-full"
        />
      </div>

      <button
        class="btn btn-secondary mt-2"
        :class="{ 'btn-disabled': loading }"
        @click="fetchTodo"
      >
        <span v-if="loading" class="loading loading-spinner"></span>
        {{ loading ? 'Loading...' : 'Fetch Todo' }}
      </button>

      <div v-if="todo" class="mt-4">
        <div class="card bg-base-200">
          <div class="card-body">
            <h3 class="card-title text-sm">{{ todo.title }}</h3>
            <div class="flex gap-4 mt-2">
              <span class="badge" :class="todo.completed ? 'badge-success' : 'badge-warning'">
                {{ todo.completed ? 'Completed' : 'Incomplete' }}
              </span>
              <span class="badge badge-outline">ID: {{ todo.id }}</span>
            </div>
          </div>
        </div>
      </div>

      <div v-else-if="error" class="alert alert-error mt-4">
        <span>{{ error }}</span>
      </div>

      <div v-else class="alert alert-info mt-4">
        Enter an ID and click the button to fetch a todo.
      </div>
    </div>
  </div>
</template>

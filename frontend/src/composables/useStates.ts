import { shallowRef } from 'vue'
import type { UsState } from '../types/state'

export function useStates() {
  const states = shallowRef<UsState[]>([])
  const loading = shallowRef(false)
  const error = shallowRef<string | null>(null)

  async function fetchStates() {
    loading.value = true
    error.value = null
    try {
      const res = await fetch('/api/states')
      if (!res.ok) throw new Error(`HTTP ${res.status}`)
      states.value = await res.json()
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Failed to load states'
    } finally {
      loading.value = false
    }
  }

  return { states, loading, error, fetchStates }
}

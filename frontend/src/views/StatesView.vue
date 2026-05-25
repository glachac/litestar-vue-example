<script setup lang="ts">
import { onMounted, shallowRef, computed } from 'vue'
import { useStates } from '../composables/useStates'
import TypeAhead from '../components/TypeAhead.vue'
import type { TypeAheadItem } from '../components/TypeAhead.vue'

const { states, loading, error, fetchStates } = useStates()
const selectedAbbr = shallowRef('')

const typeAheadItems = computed<TypeAheadItem[]>(() =>
  states.value.map((s) => ({ label: s.name, value: s.abbr })),
)

const selectedState = computed(() =>
  states.value.find((s) => s.abbr === selectedAbbr.value) ?? null,
)

onMounted(fetchStates)
</script>

<template>
  <div class="card bg-base-100 shadow-xl max-w-lg mx-auto">
    <div class="card-body">
      <h2 class="card-title">US State Type-Ahead</h2>
      <p>
        All 50 states are loaded from the backend once on page load,
        then filtered entirely on the client for instant results.
      </p>

      <div v-if="loading" class="flex justify-center py-8">
        <span class="loading loading-spinner loading-lg"></span>
      </div>

      <div v-else-if="error" class="alert alert-error mt-4">
        <span>{{ error }}</span>
        <button class="btn btn-sm" @click="fetchStates">Retry</button>
      </div>

      <template v-else>
        <div class="form-control mt-4">
          <label class="label">
            <span class="label-text">Choose a state</span>
          </label>
          <TypeAhead
            v-model="selectedAbbr"
            :items="typeAheadItems"
            placeholder="Type a state name or abbreviation..."
          />
        </div>

        <div v-if="selectedState" class="alert alert-success mt-4">
          <span>
            Selected: <strong>{{ selectedState.name }}</strong>
            <span class="badge badge-outline ml-2">{{ selectedState.abbr }}</span>
          </span>
        </div>
      </template>
    </div>
  </div>
</template>

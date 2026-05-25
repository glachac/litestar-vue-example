<script setup lang="ts">
import { ref, computed } from 'vue'

export interface TypeAheadItem {
  label: string
  value: string
}

const props = defineProps<{
  items: TypeAheadItem[]
  placeholder?: string
  modelValue: string
}>()

const emit = defineEmits<{
  'update:modelValue': [value: string]
}>()

const query = ref('')
const isOpen = ref(false)
const activeIndex = ref(-1)
const inputRef = ref<HTMLInputElement | null>(null)

const filteredItems = computed(() => {
  if (!query.value.trim()) return props.items
  const q = query.value.toLowerCase()
  return props.items.filter(
    (item) =>
      item.label.toLowerCase().includes(q) ||
      item.value.toLowerCase().includes(q),
  )
})

function select(item: TypeAheadItem) {
  query.value = item.label
  emit('update:modelValue', item.value)
  isOpen.value = false
  activeIndex.value = -1
}

function onInput() {
  isOpen.value = true
  activeIndex.value = -1
  emit('update:modelValue', '')
}

function onKeydown(e: KeyboardEvent) {
  if (!isOpen.value) return

  if (e.key === 'ArrowDown') {
    e.preventDefault()
    activeIndex.value = Math.min(activeIndex.value + 1, filteredItems.value.length - 1)
  } else if (e.key === 'ArrowUp') {
    e.preventDefault()
    activeIndex.value = Math.max(activeIndex.value - 1, 0)
  } else if (e.key === 'Enter' && activeIndex.value >= 0) {
    e.preventDefault()
    select(filteredItems.value[activeIndex.value])
  } else if (e.key === 'Escape') {
    isOpen.value = false
    activeIndex.value = -1
  }
}

function onBlur() {
  setTimeout(() => {
    isOpen.value = false
    activeIndex.value = -1
  }, 200)
}

function highlight(text: string, queryStr: string) {
  if (!queryStr.trim()) return text
  const idx = text.toLowerCase().indexOf(queryStr.toLowerCase())
  if (idx === -1) return text
  return text.slice(0, idx) +
    '<mark class="bg-warning/30 rounded px-0.5">' +
    text.slice(idx, idx + queryStr.length) +
    '</mark>' +
    text.slice(idx + queryStr.length)
}
</script>

<template>
  <div class="relative">
    <input
      ref="inputRef"
      v-model="query"
      type="text"
      :placeholder="placeholder ?? 'Type to search...'"
      class="input input-bordered w-full"
      @input="onInput"
      @keydown="onKeydown"
      @blur="onBlur"
      @focus="isOpen = true"
    />
    <ul
      v-if="isOpen && filteredItems.length > 0"
      class="absolute z-10 mt-1 w-full bg-base-100 border border-base-300 rounded-box shadow-xl max-h-60 overflow-y-auto"
    >
      <li
        v-for="(item, index) in filteredItems"
        :key="item.value"
        :class="[
          'px-4 py-2 cursor-pointer',
          index === activeIndex ? 'bg-primary/20' : 'hover:bg-base-200',
        ]"
        @mousedown.prevent="select(item)"
        @mouseenter="activeIndex = index"
      >
        <span v-html="highlight(item.label, query)"></span>
        <span class="text-xs text-base-content/50 ml-2">{{ item.value }}</span>
      </li>
    </ul>
    <div
      v-if="isOpen && query.trim() && filteredItems.length === 0"
      class="absolute z-10 mt-1 w-full bg-base-100 border border-base-300 rounded-box shadow-xl p-4 text-base-content/50"
    >
      No results found
    </div>
  </div>
</template>

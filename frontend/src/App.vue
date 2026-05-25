<script setup lang="ts">
import NavBar from './components/NavBar.vue'
</script>

<template>
  <NavBar />
  <main class="container mx-auto px-4">
    <RouterView />
  </main>
</template>

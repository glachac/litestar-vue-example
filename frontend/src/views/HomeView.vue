<script setup lang="ts">
</script>

<template>
  <div class="hero bg-base-200 rounded-box p-8 mb-8">
    <div class="hero-content text-center">
      <div class="max-w-md">
        <h1 class="text-5xl font-bold text-primary">Litestar + Vue</h1>
        <p class="py-6">
          A full-stack example using Litestar (Python) and Vue 3 (TypeScript)
          with daisyUI components.
        </p>
      </div>
    </div>
  </div>

  <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
    <RouterLink to="/word" class="card bg-base-100 shadow-xl hover:shadow-2xl transition-shadow">
      <div class="card-body">
        <h2 class="card-title text-primary">Random Word</h2>
        <p>Fetch a random word from the Litestar backend.</p>
      </div>
    </RouterLink>

    <RouterLink to="/todo" class="card bg-base-100 shadow-xl hover:shadow-2xl transition-shadow">
      <div class="card-body">
        <h2 class="card-title text-secondary">External API</h2>
        <p>Fetch data from JSONPlaceholder via the Litestar backend.</p>
      </div>
    </RouterLink>

    <RouterLink to="/form" class="card bg-base-100 shadow-xl hover:shadow-2xl transition-shadow">
      <div class="card-body">
        <h2 class="card-title text-accent">Submit Form</h2>
        <p>Send data to the server and see the response.</p>
      </div>
    </RouterLink>

    <RouterLink to="/states" class="card bg-base-100 shadow-xl hover:shadow-2xl transition-shadow">
      <div class="card-body">
        <h2 class="card-title">Type-Ahead</h2>
        <p>Autocomplete for US states, data fetched from the backend.</p>
      </div>
    </RouterLink>
  </div>
</template>

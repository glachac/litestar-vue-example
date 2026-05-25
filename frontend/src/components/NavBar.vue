<script setup lang="ts">
</script>

<template>
  <div class="navbar bg-base-300 shadow-lg mb-6">
    <div class="navbar-start">
      <a class="btn btn-ghost text-xl" href="/">Litestar Vue</a>
    </div>
    <div class="navbar-center hidden lg:flex">
      <ul class="menu menu-horizontal px-1">
        <li><RouterLink to="/" class="btn btn-ghost">Home</RouterLink></li>
        <li><RouterLink to="/word" class="btn btn-ghost">Random Word</RouterLink></li>
        <li><RouterLink to="/todo" class="btn btn-ghost">External API</RouterLink></li>
        <li><RouterLink to="/form" class="btn btn-ghost">Submit Form</RouterLink></li>
        <li><RouterLink to="/states" class="btn btn-ghost">Type-Ahead</RouterLink></li>
      </ul>
    </div>
    <div class="navbar-end">
      <div class="dropdown dropdown-end">
        <div tabindex="0" role="button" class="btn btn-ghost lg:hidden">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h8m-8 6h16" />
          </svg>
        </div>
        <ul tabindex="0" class="menu dropdown-content bg-base-100 rounded-box z-1 mt-3 w-52 p-2 shadow">
          <li><RouterLink to="/">Home</RouterLink></li>
          <li><RouterLink to="/word">Random Word</RouterLink></li>
          <li><RouterLink to="/todo">External API</RouterLink></li>
          <li><RouterLink to="/form">Submit Form</RouterLink></li>
          <li><RouterLink to="/states">Type-Ahead</RouterLink></li>
        </ul>
      </div>
    </div>
  </div>
</template>

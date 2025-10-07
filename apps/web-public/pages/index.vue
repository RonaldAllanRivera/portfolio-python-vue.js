<template>
  <main>
    <h1>Public Site</h1>
    <p>Status: {{ status }}</p>
  </main>
</template>

<script setup lang="ts">
const config = useRuntimeConfig()
const { data } = await useFetch(`${config.public.apiBase}/v1/health`)
const status = computed(() => data.value?.status || 'unknown')
</script>

<style scoped>
main { padding: 2rem; font-family: system-ui, -apple-system, Segoe UI, Roboto, Ubuntu, Cantarell, Noto Sans, Helvetica, Arial, "Apple Color Emoji", "Segoe UI Emoji"; }
h1 { margin-bottom: .5rem; }
</style>

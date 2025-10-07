<template>
  <main>
    <h1>Admin</h1>
    <p>Status: {{ status }}</p>
  </main>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import http from '../services/http'

const status = ref('loading')

onMounted(async () => {
  try {
    const { data } = await http.get('/v1/health')
    status.value = data.status
  } catch (e) {
    status.value = 'error'
  }
})
</script>

<style scoped>
main { padding: 2rem; font-family: system-ui, -apple-system, Segoe UI, Roboto, Ubuntu, Cantarell, Noto Sans, Helvetica, Arial, "Apple Color Emoji", "Segoe UI Emoji"; }
h1 { margin-bottom: .5rem; }
</style>

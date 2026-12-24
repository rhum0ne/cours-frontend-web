<script setup>
import { RouterView } from 'vue-router'
</script>

<template>
  <p>URL courante : {{ $route.fullPath }}</p>
  <RouterView />
</template>
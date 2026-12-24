<script setup>
import { ref, onMounted } from 'vue'
import { quizService } from '../../api/QuizApiService'

const size = ref(0)
const scores = ref([])
const message = ref('Chargement...')

onMounted(async () => {
  try {
    const info = await quizService.getQuizInfo()
    size.value = info.size
    scores.value = info.scores
    message.value = info.size === 0 ? "Aucune question pour l'instant." : ''
  } catch {
    message.value = 'Erreur : API injoignable'
  }
})
</script>

<template>
  <div class="columns">
    <div class="stack">
      <h1>Quiz App</h1>
      <p v-if="message">{{ message }}</p>
      <RouterLink v-if="size > 0" to="/quiz" class="card">
        <h2>Démarrer le quiz →</h2>
        <p>{{ size }} question{{ size > 1 ? 's' : '' }}</p>
      </RouterLink>
      <RouterLink to="/admin">Admin</RouterLink>
    </div>

    <div class="card stack">
      <h2>Podium</h2>
      <p v-if="scores.length === 0">Aucun score.</p>
      <p v-for="(s, index) in scores.slice(0, 3)" :key="index" class="row">
        {{ index + 1 }}. <span>{{ s.playerName }}</span> {{ s.score }}
      </p>
    </div>
  </div>
</template>

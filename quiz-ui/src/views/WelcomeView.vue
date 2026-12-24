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
  <div>
    <h1>Quiz App</h1>
    <p v-if="message">{{ message }}</p>
    <RouterLink v-if="size > 0" to="/quiz">Démarrer le quiz</RouterLink>

    <h2>Meilleurs scores</h2>
    <p v-if="scores.length === 0">Aucun score.</p>
    <ol>
      <li v-for="(s, index) in scores" :key="index">{{ s.playerName }} : {{ s.score }}</li>
    </ol>

    <RouterLink to="/admin">Admin</RouterLink>
  </div>
</template>

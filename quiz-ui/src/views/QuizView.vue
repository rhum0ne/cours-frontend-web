<script setup>
import { ref } from 'vue'
import { quizService } from '../../api/QuizApiService'

const step = ref('name') // 'name', puis 'question', puis 'result'
const playerName = ref('')
const size = ref(0)
const position = ref(1)
const question = ref(null)
const answers = ref([])
const score = ref(0)
const rank = ref(0)
const loading = ref(false)
const error = ref('')

// Évite les doubles clics et affiche un message si l'API échoue
async function run(action) {
  if (loading.value) return
  loading.value = true
  error.value = ''
  try {
    await action()
  } catch {
    error.value = 'Une erreur est survenue, réessaie.'
  } finally {
    loading.value = false
  }
}

function start() {
  return run(async () => {
    size.value = (await quizService.getQuizInfo()).size
    if (size.value === 0) {
      error.value = 'Aucune question pour l\'instant.'
      return
    }
    question.value = await quizService.getQuestion(1)
    step.value = 'question'
  })
}

function choose(index) {
  return run(async () => {
    // L'API attend des réponses numérotées à partir de 1
    const newAnswers = [...answers.value, index + 1]

    if (position.value < size.value) {
      question.value = await quizService.getQuestion(position.value + 1)
      position.value++
    } else {
      score.value = (await quizService.addParticipation(playerName.value, newAnswers)).score
      step.value = 'result'
      const { scores } = await quizService.getQuizInfo()
      rank.value = scores.filter((s) => s.score > score.value).length + 1
    }
    answers.value = newAnswers
  })
}
</script>

<template>
  <div class="stack center">
    <form v-if="step === 'name'" class="stack" @submit.prevent="start">
      <h1>Ton nom</h1>
      <input v-model.trim="playerName" type="text" placeholder="Ton nom..." required />
      <button type="submit" :disabled="loading">Commencer</button>
    </form>

    <div v-else-if="step === 'question'" class="stack">
      <p>Question {{ position }} / {{ size }}</p>
      <h1>{{ question.title }}</h1>
      <img v-if="question.image" :src="question.image" alt="" />
      <p>{{ question.text }}</p>
      <button
        v-for="(answer, index) in question.possibleAnswers"
        :key="index"
        class="card"
        :disabled="loading"
        @click="choose(index)"
      >
        {{ answer.text }}
      </button>
    </div>

    <div v-else class="stack">
      <h1>Bravo {{ playerName }} !</h1>
      <p>Ton score : {{ score }} / {{ size }}</p>
      <p v-if="rank">Ton classement : {{ rank }}</p>
      <RouterLink to="/" class="card">Retour à l'accueil</RouterLink>
    </div>

    <p v-if="error">{{ error }}</p>
  </div>
</template>

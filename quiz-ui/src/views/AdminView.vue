<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { quizService } from '../../api/QuizApiService'
import { logout } from '@/stores/auth'

const router = useRouter()

const questions = ref([])
const message = ref('')


const editId = ref(null) // (null = ajout question)
const title = ref('')
const text = ref('')
const image = ref('')
const position = ref(1)
const answers = ref(['', ''])
const goodAnswer = ref(null)

onMounted(() => run(loadQuestions))

async function run(action, success = '') {
  message.value = ''
  try {
    await action()
    message.value = success
  } catch {
    message.value = "Erreur : l'opération a échoué."
  }
}

async function loadQuestions() {
  const { size } = await quizService.getQuizInfo()
  const list = []
  for (let p = 1; p <= size; p++) {
    list.push(await quizService.getQuestion(p))
  }
  questions.value = list
  resetForm()
}

function resetForm() {
  editId.value = null
  title.value = ''
  text.value = ''
  image.value = ''
  position.value = questions.value.length + 1
  answers.value = ['', '']
  goodAnswer.value = null
}

function editQuestion(q) {
  message.value = ''
  editId.value = q.id
  title.value = q.title
  text.value = q.text
  image.value = q.image
  position.value = q.position
  answers.value = q.possibleAnswers.map((a) => a.text)
  goodAnswer.value = q.possibleAnswers.findIndex((a) => a.isCorrect)
}

function removeAnswer(index) {
  answers.value.splice(index, 1)
  goodAnswer.value = null
}

function chooseImage(event) {
  const file = event.target.files[0]
  if (!file) return
  const reader = new FileReader()
  reader.onload = () => (image.value = reader.result) // image en base64
  reader.readAsDataURL(file)
  event.target.value = ''
}

function submitForm() {
  const question = {
    title: title.value,
    text: text.value,
    image: image.value,
    position: position.value,
    possibleAnswers: answers.value.map((a, index) => ({
      text: a,
      isCorrect: index === goodAnswer.value
    }))
  }
  return run(async () => {
    if (editId.value === null) {
      await quizService.addQuestion(question)
    } else {
      await quizService.updateQuestion(editId.value, question)
    }
    await loadQuestions()
  }, 'Question enregistrée !')
}

function removeQuestion(q) {
  if (!confirm(`Supprimer la question « ${q.title} » ?`)) return
  return run(async () => {
    await quizService.deleteQuestion(q.id)
    await loadQuestions()
  }, 'Question supprimée !')
}

function disconnect() {
  logout()
  router.push('/')
}
</script>

<template>
  <div class="stack">
    <div class="row">
      <h1>Admin</h1>
      <button @click="disconnect">Se déconnecter</button>
    </div>
    <p v-if="message">{{ message }}</p>

    <div class="columns">
      <div class="card stack">
        <h2>Questions</h2>
        <p v-if="questions.length === 0">Aucune question.</p>
        <p v-for="q in questions" :key="q.id" class="row">
          <span>{{ q.position }}. {{ q.title }}</span>
          <button @click="editQuestion(q)">Modifier</button>
          <button @click="removeQuestion(q)">Supprimer</button>
        </p>
      </div>

      <form class="stack" @submit.prevent="submitForm">
        <h2>{{ editId === null ? 'Ajouter une question' : 'Modifier la question' }}</h2>
        <input v-model.trim="title" type="text" placeholder="Nom de la question..." required />
        <input v-model.trim="text" type="text" placeholder="Texte de la question..." required />
        <label>Position :
          <input v-model="position" type="number" min="1" :max="questions.length + (editId === null ? 1 : 0)" required />
        </label>
        <label>Image : <input type="file" accept="image/*" @change="chooseImage" /></label>
        <img v-if="image" :src="image" alt="" />
        <button v-if="image" type="button" @click="image = ''">Retirer l'image</button>

        <p>Réponses (coche la bonne) :</p>
        <p v-for="(a, index) in answers" :key="index" class="row">
          <input v-model="goodAnswer" type="radio" name="good" :value="index" required />
          <input v-model.trim="answers[index]" type="text" placeholder="Réponse..." required />
          <button v-if="answers.length > 2" type="button" @click="removeAnswer(index)">X</button>
        </p>
        <button v-if="editId === null" type="button" @click="answers.push('')">Ajouter une réponse</button>

        <button v-if="editId !== null" type="submit">Valider</button>
        <button v-if="editId !== null" type="button" @click="resetForm">Annuler</button>
      </form>
    </div>
  </div>
</template>

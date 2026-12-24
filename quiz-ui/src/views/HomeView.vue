<script setup>
import { quizService } from '../../api/QuizApiService';

import { ref } from 'vue'

const question_name = ref("");
const question_text = ref("");
const answer = ref('');
const answers = ref([]);
const answers_bool = ref([]);
const message = ref('');

function addAnswer(a) {
  if(a.trim() === "") {
    answer.value = '';
    return;
  }
  answers.value.push(a);
  answers_bool.value.push(false);
  answer.value = '';
}

async function submitForm() {
  if(!isFormValid()) {
    return;
  }
  message.value = '';
  try {
    // La nouvelle question est ajoutée à la fin du quiz
    const { size } = await quizService.getQuizInfo();
    await quizService.addQuestion({
      title: question_name.value,
      text: question_text.value,
      image: "",
      position: size + 1,
      possibleAnswers: answers.value.map((answer, index) => ({
        text: answer,
        isCorrect: answers_bool.value[index]
      }))
    });
    resetForm();
    message.value = 'Question ajoutée !';
  } catch {
    message.value = "Erreur : la question n'a pas été ajoutée.";
  }
}

function resetForm() {
  question_name.value = '';
  question_text.value = '';
  answer.value = '';
  answers.value = [];
  answers_bool.value = [];
}


function setGoodAnswer(index) {
  for(let i = 0; i < answers_bool.value.length; i++) {
    answers_bool.value[i] = false;
  }
  answers_bool.value[index] = true;
}

function isFormValid() {
  if(question_name.value.trim() === "" || question_text.value.trim() === "") {
    alert("Veuillez remplir le nom et le texte de la question !");
    return false;
  }
  let isThereGoodAnswer = false;
  for(let i = 0; i < answers.value.length; i++) {
    if(answers_bool.value[i]) {
      isThereGoodAnswer = true;
      return true;
    }
  }
  if(!isThereGoodAnswer) {
    alert("Veuillez sélectionner une bonne réponse !");
    return false; 
  }
}

</script>

<template>
  <h1>Quiz App</h1>

  <form>
    <input v-model="question_name" type="text" placeholder="Nom de la question..." />
    <input v-model="question_text" type="text" placeholder="Texte de la question..." />
    <label for="answer">Ajouter une réponse :</label>
    <input v-model="answer" type="text" placeholder="Ajouter une réponse..." />
    <input type="button" value="Confirmer" @click="addAnswer(answer)" />
    <div>
      <div v-for="(answer, index) in answers" :key="index">
        <p>{{ answer }}</p>
        <input type="radio" @click="setGoodAnswer(index)" name="answers" />
      </div>
    </div>
    <input type="button" @click="submitForm" value="Valider" />
    <p v-if="message">{{ message }}</p>
  </form>
</template>

<style scoped>

</style>

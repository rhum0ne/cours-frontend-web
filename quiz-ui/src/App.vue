<script setup>
import HelloWorld from './components/HelloWorld.vue'
import TheWelcome from './components/TheWelcome.vue'

import { ref } from 'vue'

const question_name = ref("");
const question_text = ref("");
const answer = ref('');
const answers = ref([]);
const answers_bool = ref([]);

function addAnswer(a) {
  if(a.trim() === "") {
    answer.value = '';
    return;
  }
  answers.value.push(a);
  answers_bool.value.push(false);
  answer.value = '';
}

function submitForm() {
  if(!isFormValid()) {
    return;
  }
  data = {
    name: question_name.value,
    text: question_text.value,
    possibleAnswers: answers.value.map((answer, index) => ({
      text: answer,
      isGoodAnswer: answers_bool.value[index]
    }))
  }
  console.log(data);
}


function setGoodAnswer(index) {
  for(let i = 0; i < answers_bool.value.length; i++) {
    answers_bool.value[i] = false;
  }
  answers_bool.value[index] = true;

  for(let i = 0; i < answers_bool.value.length; i++) {
    console.log(answers_bool.value[i] + " : " + answers.value[i]);
  }
}

function isFormValid() {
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
    <input type="submit" @click="submitForm" value="Valider" />
  </form>
</template>

<style scoped>

</style>

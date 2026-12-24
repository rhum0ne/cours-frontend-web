<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { login } from '@/stores/auth'

const router = useRouter()

const password = ref('');
const loading = ref(false);
const error = ref('');

async function onSubmit() {
    loading.value = true;
    error.value = '';
    try {
        await login(password.value);
        router.push('/admin');
    } catch (err) {
        error.value = err.response?.status === 401 ? 'Mot de passe incorrect' : 'Erreur : API injoignable';
    } finally {
        loading.value = false;
    }
}
</script>

<template>
    <form class="stack center" @submit.prevent="onSubmit">
        <h1>Connexion</h1>
        <label for="password">Mot de passe :</label>
        <input v-model="password" type="password" id="password" required />
        <button type="submit" :disabled="loading">Se connecter</button>
        <p v-if="error">{{ error }}</p>
    </form>
</template>
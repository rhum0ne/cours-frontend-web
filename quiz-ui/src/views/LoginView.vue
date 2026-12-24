<script>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const password = ref('');
const loading = ref(false);

async function onSubmit() {
    loading.value = true;
    try {
        await auth.login(password.value);
        router.push('/');
    } catch (err) {
        console.error('Mot de passe incorrect', err);
    } finally {
        loading.value = false;
    }
}
</script>

<template>
    <form @submit.prevent="onSubmit">
        <h1>Connexion</h1>
        <label for="password">Mot de passe :</label>
        <input v-model="password" type="password" id="password" required />
        <button type="submit" :disabled="loading">Se connecter</button>
    </form>
</template>
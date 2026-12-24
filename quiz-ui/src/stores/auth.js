import { ref, computed } from 'vue'
import { http } from '../../api/http'

const token = ref(localStorage.getItem('token'))   // créée une seule fois

export const isAuthenticated = computed(() => !!token.value)

export function getToken() {
  return token.value
}

export async function login(password) {
  const { data } = await http.post('/login', { password })
  token.value = data.token
  localStorage.setItem('token', data.token)
}

export function logout() {
  token.value = null
  localStorage.removeItem('token')
}
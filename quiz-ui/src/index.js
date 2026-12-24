import { createRouter, createWebHistory } from 'vue-router'
import App from '@/App.vue'
import LoginView from '@/views/LoginView.vue'
import { isAuthenticated } from '@/stores/auth'
import AdminView from './views/AdminView.vue'
import WelcomeView from './views/WelcomeView.vue'
import QuizView from './views/QuizView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'welcome', component: WelcomeView },
    { path: '/quiz', name: 'quiz', component: QuizView },
    { path: '/login', name: 'login', component: LoginView },
    { path: '/admin', name: 'admin', component: AdminView, meta: { requiresAuth: true } }
    // {
    //   path: '/questions/new',
    //   name: 'question-create',
    //   component: QuestionFormView,
    //   meta: { requiresAuth: true },     // page protégée
    // },
  ],
})

router.beforeEach((to) => {
  if (to.meta.requiresAuth && !isAuthenticated.value) {
    return { name: 'login' }            // redirige au lieu de continuer
  }
  if (to.name === 'login' && isAuthenticated.value) {
    return { name: 'admin' }
  }
})
console.log(isAuthenticated.value);

export default router
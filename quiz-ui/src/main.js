import './assets/style.css'

import { createApp } from 'vue'
import router from './index'
import App from './App.vue'

const app = createApp(App);
app.use(router);

app.mount('#app');
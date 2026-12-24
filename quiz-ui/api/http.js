import axios from "axios";

export const http = axios.create({baseURL: import.meta.env.VITE_API_URL});

http.interceptors.request.use((config) => {
    const auth = useAuthStore()
  if (auth.token) {
    config.headers.Authorization = `Bearer ${auth.token}`
  }
  return config
})

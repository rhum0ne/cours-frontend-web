import axios from "axios";
import { getToken } from "../src/stores/auth";

export const http = axios.create({baseURL: import.meta.env.VITE_API_URL});

http.interceptors.request.use((config) => {
  const token = getToken()
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

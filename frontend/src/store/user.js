import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 10000
})

export const useUserStore = defineStore('user', () => {
  const token = ref(localStorage.getItem('ecy_token') || '')
  const userInfo = ref(null)

  const isLoggedIn = computed(() => !!token.value)

  async function login(username, password) {
    const formData = new FormData()
    formData.append('username', username)
    formData.append('password', password)

    const response = await api.post('/user/login', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })

    token.value = response.data.access_token
    localStorage.setItem('ecy_token', token.value)
    api.defaults.headers.common['Authorization'] = `Bearer ${token.value}`

    await fetchUserInfo()
    return true
  }

  async function register(username, email, password) {
    await api.post('/user/register', {
      username,
      email,
      password
    })
    return true
  }

  async function fetchUserInfo() {
    if (!token.value) return
    try {
      api.defaults.headers.common['Authorization'] = `Bearer ${token.value}`
      const response = await api.get('/user/me')
      userInfo.value = response.data
    } catch (error) {
      logout()
    }
  }

  function logout() {
    token.value = ''
    userInfo.value = null
    localStorage.removeItem('ecy_token')
    delete api.defaults.headers.common['Authorization']
  }

  // 初始化时恢复token
  if (token.value) {
    api.defaults.headers.common['Authorization'] = `Bearer ${token.value}`
  }

  return {
    token,
    userInfo,
    isLoggedIn,
    login,
    register,
    fetchUserInfo,
    logout
  }
})

import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authAPI } from '../api/auth'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(null)
  const accessToken = ref(localStorage.getItem('access_token') || '')
  const refreshToken = ref(localStorage.getItem('refresh_token') || '')

  const isAuthenticated = computed(() => !!accessToken.value)
  const userRole = computed(() => user.value?.role || '')
  const isAdmin = computed(() => ['admin', 'moderator'].includes(userRole.value))
  const userName = computed(() => user.value?.full_name || user.value?.email || '')

  async function login(email, password) {
    const response = await authAPI.login(email, password)
    accessToken.value = response.data.access
    refreshToken.value = response.data.refresh
    localStorage.setItem('access_token', response.data.access)
    localStorage.setItem('refresh_token', response.data.refresh)
    await fetchProfile()
    return response
  }

  async function register(data) {
    const response = await authAPI.register(data)
    return response
  }

  async function fetchProfile() {
    try {
      const response = await authAPI.getProfile()
      user.value = response.data
    } catch (error) {
      if (error.response?.status === 401) {
        logout()
      }
    }
  }

  function logout() {
    user.value = null
    accessToken.value = ''
    refreshToken.value = ''
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
  }

  async function init() {
    if (accessToken.value) {
      await fetchProfile()
    }
  }

  return {
    user, accessToken, refreshToken,
    isAuthenticated, userRole, isAdmin, userName,
    login, register, fetchProfile, logout, init,
  }
})

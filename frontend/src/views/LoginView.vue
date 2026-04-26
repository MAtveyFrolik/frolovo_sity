<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useNotificationsStore } from '../stores/notifications'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()
const notifications = useNotificationsStore()

const email = ref('')
const password = ref('')
const loading = ref(false)

async function handleLogin() {
  if (!email.value || !password.value) {
    notifications.showToast('Заполните все поля', 'error')
    return
  }

  loading.value = true
  try {
    await authStore.login(email.value, password.value)
    
    // Redirect
    const redirectPath = route.query.redirect || (authStore.isAdmin ? '/admin/appeals' : '/profile')
    router.push(redirectPath)
    
    notifications.showToast('Вы успешно вошли', 'success')
  } catch (error) {
    const msg = error.response?.data?.detail || 'Неверный email или пароль'
    notifications.showToast(msg, 'error')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="page-header">
    <div class="container">
      <h1 class="page-title">Авторизация</h1>
    </div>
  </div>

  <section class="section" style="background-color: var(--bg-color);">
    <div class="container" style="display: flex; justify-content: center;">
      <div class="info-card" style="width: 100%; max-width: 480px; padding: 40px;">
        <h2 style="font-size: 24px; margin-bottom: 24px; text-align: center;">Вход в личный кабинет</h2>
        
        <form @submit.prevent="handleLogin" style="display: flex; flex-direction: column; gap: 20px;">
          <div>
            <label for="email" style="display: block; margin-bottom: 8px; font-weight: 500;">Email</label>
            <input 
              id="email" 
              type="email" 
              v-model="email" 
              class="form-control" 
              style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px;"
              required
            >
          </div>
          <div>
            <label for="password" style="display: block; margin-bottom: 8px; font-weight: 500;">Пароль</label>
            <input 
              id="password" 
              type="password" 
              v-model="password" 
              class="form-control" 
              style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px;"
              required
            >
          </div>
          <button type="submit" class="btn btn-primary" :disabled="loading" style="width: 100%; justify-content: center; margin-top: 8px;">
            <span v-if="loading">Вход...</span>
            <span v-else>Войти</span>
          </button>
        </form>

        <div style="margin-top: 24px; text-align: center; color: var(--text-gray);">
          Нет аккаунта? <router-link to="/register" style="color: var(--primary); text-decoration: none; font-weight: 500;">Зарегистрироваться</router-link>
        </div>
      </div>
    </div>
  </section>
</template>

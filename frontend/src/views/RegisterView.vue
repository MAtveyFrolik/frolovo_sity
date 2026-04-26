<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useNotificationsStore } from '../stores/notifications'

const router = useRouter()
const authStore = useAuthStore()
const notifications = useNotificationsStore()

const form = ref({
  full_name: '',
  email: '',
  phone: '',
  password: '',
  password_confirm: ''
})
const loading = ref(false)

async function handleRegister() {
  if (form.value.password !== form.value.password_confirm) {
    notifications.showToast('Пароли не совпадают', 'error')
    return
  }

  loading.value = true
  try {
    await authStore.register({
      full_name: form.value.full_name,
      email: form.value.email,
      phone: form.value.phone,
      password: form.value.password
    })
    
    // Auto login
    await authStore.login(form.value.email, form.value.password)
    
    router.push('/profile')
    notifications.showToast('Регистрация прошла успешно', 'success')
  } catch (error) {
    const data = error.response?.data
    let msg = 'Ошибка регистрации'
    if (data?.email) msg = 'Пользователь с таким email уже существует'
    else if (data?.password) msg = 'Пароль слишком простой'
    
    notifications.showToast(msg, 'error')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="page-header">
    <div class="container">
      <h1 class="page-title">Регистрация</h1>
    </div>
  </div>

  <section class="section" style="background-color: var(--bg-color);">
    <div class="container" style="display: flex; justify-content: center;">
      <div class="info-card" style="width: 100%; max-width: 500px; padding: 40px;">
        <h2 style="font-size: 24px; margin-bottom: 24px; text-align: center;">Создание аккаунта</h2>
        
        <form @submit.prevent="handleRegister" style="display: flex; flex-direction: column; gap: 20px;">
          <div>
            <label for="full_name" style="display: block; margin-bottom: 8px; font-weight: 500;">ФИО *</label>
            <input 
              id="full_name" 
              type="text" 
              v-model="form.full_name" 
              class="form-control" 
              style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px;"
              required
            >
          </div>
          <div>
            <label for="email" style="display: block; margin-bottom: 8px; font-weight: 500;">Email *</label>
            <input 
              id="email" 
              type="email" 
              v-model="form.email" 
              class="form-control" 
              style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px;"
              required
            >
          </div>
          <div>
            <label for="phone" style="display: block; margin-bottom: 8px; font-weight: 500;">Телефон</label>
            <input 
              id="phone" 
              type="tel" 
              v-model="form.phone" 
              class="form-control" 
              style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px;"
              placeholder="+7 (___) ___-__-__"
            >
          </div>
          <div>
            <label for="password" style="display: block; margin-bottom: 8px; font-weight: 500;">Пароль *</label>
            <input 
              id="password" 
              type="password" 
              v-model="form.password" 
              class="form-control" 
              style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px;"
              required
              minlength="6"
            >
          </div>
          <div>
            <label for="password_confirm" style="display: block; margin-bottom: 8px; font-weight: 500;">Подтверждение пароля *</label>
            <input 
              id="password_confirm" 
              type="password" 
              v-model="form.password_confirm" 
              class="form-control" 
              style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px;"
              required
            >
          </div>
          <button type="submit" class="btn btn-primary" :disabled="loading" style="width: 100%; justify-content: center; margin-top: 8px;">
            <span v-if="loading">Создание...</span>
            <span v-else>Зарегистрироваться</span>
          </button>
        </form>

        <div style="margin-top: 24px; text-align: center; color: var(--text-gray);">
          Уже есть аккаунт? <router-link to="/login" style="color: var(--primary); text-decoration: none; font-weight: 500;">Войти</router-link>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useAppealsStore } from '../stores/appeals'
import { useCategoriesStore } from '../stores/categories'
import { useNotificationsStore } from '../stores/notifications'

const router = useRouter()
const authStore = useAuthStore()
const appealsStore = useAppealsStore()
const categoriesStore = useCategoriesStore()
const notifications = useNotificationsStore()

const form = ref({
  title: '',
  category: '',
  content: '',
  author_name: '',
  author_email: '',
  author_phone: ''
})
const files = ref([])
const loading = ref(false)

onMounted(() => {
  categoriesStore.fetchCategories()
  
  if (authStore.isAuthenticated) {
    form.value.author_name = authStore.user?.full_name || ''
    form.value.author_email = authStore.user?.email || ''
    form.value.author_phone = authStore.user?.phone || ''
  }
})

function handleFileChange(e) {
  files.value = Array.from(e.target.files)
}

async function submitAppeal() {
  if (!form.value.title || !form.value.category || !form.value.content) {
    notifications.showToast('Заполните все обязательные поля', 'error')
    return
  }

  if (!authStore.isAuthenticated && (!form.value.author_name || !form.value.author_email || !form.value.author_phone)) {
    notifications.showToast('Укажите контактные данные', 'error')
    return
  }

  loading.value = true
  const formData = new FormData()
  formData.append('title', form.value.title)
  formData.append('category', form.value.category)
  formData.append('content', form.value.content)
  
  if (!authStore.isAuthenticated) {
    formData.append('author_name', form.value.author_name)
    formData.append('author_email', form.value.author_email)
    formData.append('author_phone', form.value.author_phone)
  }

  files.value.forEach(file => {
    formData.append('files', file)
  })

  try {
    const appeal = await appealsStore.createAppeal(formData)
    notifications.showToast('Обращение успешно отправлено', 'success')
    
    if (authStore.isAuthenticated) {
      router.push(`/appeals/${appeal.id}`)
    } else {
      // For guests, we can't redirect to detail view without auth, redirect to home
      router.push('/')
      notifications.showToast('Номер вашего обращения: ' + appeal.id, 'success')
    }
  } catch (error) {
    notifications.showToast('Ошибка при отправке обращения', 'error')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="page-header">
    <div class="container">
      <h1 class="page-title">Подать обращение</h1>
      <div class="breadcrumb">
        <router-link to="/">Главная</router-link>
        <span class="separator">/</span>
        <span class="current">Подать обращение</span>
      </div>
    </div>
  </div>

  <section class="section" style="background-color: var(--bg-color);">
    <div class="container" style="display: flex; justify-content: center;">
      <div class="info-card" style="width: 100%; max-width: 800px; padding: 40px;">
        
        <div v-if="!authStore.isAuthenticated" style="background: rgba(15,59,108,0.05); border: 1px solid rgba(15,59,108,0.2); padding: 16px; border-radius: 4px; margin-bottom: 32px;">
          <h3 style="font-size: 16px; color: var(--primary); margin-bottom: 8px;">Вы не авторизованы</h3>
          <p style="font-size: 14px; line-height: 1.5; margin-bottom: 12px;">
            Вы можете подать обращение как гость, но не сможете отслеживать его статус онлайн. 
            Ответ будет отправлен на указанный вами email.
          </p>
          <div style="display: flex; gap: 16px;">
            <router-link to="/login?redirect=/appeals/create" class="btn btn-primary btn-sm">Войти</router-link>
            <router-link to="/register" class="btn btn-outline btn-sm">Зарегистрироваться</router-link>
          </div>
        </div>

        <form @submit.prevent="submitAppeal" style="display: flex; flex-direction: column; gap: 24px;">
          
          <div v-if="!authStore.isAuthenticated">
            <h3 style="font-size: 18px; margin-bottom: 16px; border-bottom: 1px solid var(--border-color); padding-bottom: 8px;">Контактные данные</h3>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px;">
              <div style="grid-column: 1 / -1;">
                <label style="display: block; margin-bottom: 8px; font-weight: 500;">ФИО *</label>
                <input type="text" v-model="form.author_name" class="form-control" style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px;" required>
              </div>
              <div>
                <label style="display: block; margin-bottom: 8px; font-weight: 500;">Email *</label>
                <input type="email" v-model="form.author_email" class="form-control" style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px;" required>
              </div>
              <div>
                <label style="display: block; margin-bottom: 8px; font-weight: 500;">Телефон *</label>
                <input type="tel" v-model="form.author_phone" class="form-control" style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px;" required>
              </div>
            </div>
          </div>

          <div>
            <h3 style="font-size: 18px; margin-bottom: 16px; border-bottom: 1px solid var(--border-color); padding-bottom: 8px;">Суть обращения</h3>
            
            <div style="display: flex; flex-direction: column; gap: 16px;">
              <div>
                <label style="display: block; margin-bottom: 8px; font-weight: 500;">Тема обращения *</label>
                <input type="text" v-model="form.title" class="form-control" style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px;" placeholder="Кратко опишите проблему" required>
              </div>
              
              <div>
                <label style="display: block; margin-bottom: 8px; font-weight: 500;">Категория *</label>
                <select v-model="form.category" class="form-control" style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px; background: white;" required>
                  <option value="" disabled>Выберите категорию</option>
                  <option v-for="cat in categoriesStore.categories" :key="cat.id" :value="cat.id">{{ cat.name }}</option>
                </select>
              </div>
              
              <div>
                <label style="display: block; margin-bottom: 8px; font-weight: 500;">Текст обращения *</label>
                <textarea v-model="form.content" class="form-control" style="width: 100%; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px; min-height: 150px; resize: vertical;" placeholder="Подробно опишите суть проблемы или предложения..." required></textarea>
              </div>

              <div>
                <label style="display: block; margin-bottom: 8px; font-weight: 500;">Прикрепить файлы (фото, документы)</label>
                <input type="file" multiple @change="handleFileChange" style="display: block; width: 100%; padding: 8px 0;">
                <p style="font-size: 12px; color: var(--text-gray); margin-top: 4px;">Максимум 10 МБ. Допустимые форматы: JPG, PNG, PDF, DOCX.</p>
              </div>
            </div>
          </div>

          <div style="background: #f9f9f9; padding: 16px; border-radius: 4px; font-size: 13px; color: var(--text-gray); line-height: 1.5;">
            Нажимая кнопку «Отправить», вы даете согласие на обработку своих персональных данных в соответствии с Федеральным законом от 27.07.2006 года №152-ФЗ «О персональных данных».
          </div>

          <button type="submit" class="btn btn-primary" :disabled="loading" style="padding: 14px; font-size: 16px; display: flex; justify-content: center; align-items: center; gap: 8px;">
            <svg v-if="!loading" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="20" height="20"><path d="M22 2L11 13"/><path d="M22 2l-7 20-4-9-9-4 20-7z"/></svg>
            <span v-if="loading">Отправка...</span>
            <span v-else>Отправить обращение</span>
          </button>
        </form>

      </div>
    </div>
  </section>
</template>

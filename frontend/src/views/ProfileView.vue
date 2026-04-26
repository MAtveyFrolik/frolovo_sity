<script setup>
import ProfileSidebar from '../components/ProfileSidebar.vue'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
</script>

<template>
  <div class="page-header">
    <div class="container">
      <h1 class="page-title">Личный кабинет</h1>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="profile-layout" style="display: grid; grid-template-columns: 280px 1fr; gap: 32px; align-items: start;">
        
        <ProfileSidebar />

        <div class="profile-content">
          <div class="info-card" style="padding: 32px; background: white; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.05); border: 1px solid var(--border-color);">
            <h2 style="font-size: 24px; margin-bottom: 24px;">Персональные данные</h2>
            
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 24px;">
              <div>
                <label style="display: block; color: var(--text-gray); margin-bottom: 8px; font-size: 14px;">ФИО</label>
                <div style="font-weight: 500; font-size: 16px;">{{ authStore.user?.full_name || 'Не указано' }}</div>
              </div>
              <div>
                <label style="display: block; color: var(--text-gray); margin-bottom: 8px; font-size: 14px;">Email</label>
                <div style="font-weight: 500; font-size: 16px;">{{ authStore.user?.email }}</div>
              </div>
              <div>
                <label style="display: block; color: var(--text-gray); margin-bottom: 8px; font-size: 14px;">Телефон</label>
                <div style="font-weight: 500; font-size: 16px;">{{ authStore.user?.phone || 'Не указано' }}</div>
              </div>
              <div>
                <label style="display: block; color: var(--text-gray); margin-bottom: 8px; font-size: 14px;">Дата регистрации</label>
                <div style="font-weight: 500; font-size: 16px;">{{ new Date(authStore.user?.date_joined).toLocaleDateString() }}</div>
              </div>
            </div>

            <div style="margin-top: 32px; padding-top: 32px; border-top: 1px solid var(--border-color);">
              <h3 style="font-size: 18px; margin-bottom: 16px;">Настройки</h3>
              <p style="color: var(--text-gray); margin-bottom: 16px;">
                Для изменения персональных данных, пожалуйста, обратитесь в службу поддержки портала.
              </p>
            </div>
          </div>
        </div>

      </div>
    </div>
  </section>
</template>

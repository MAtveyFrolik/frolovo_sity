<script setup>
import { onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import ProfileSidebar from '../components/ProfileSidebar.vue'
import { useAppealsStore } from '../stores/appeals'

const store = useAppealsStore()
const router = useRouter()

onMounted(() => {
  store.fetchMyAppeals()
})

const getStatusBadgeClass = (status) => {
  const map = {
    'new': 'bg-blue-100 text-blue-800',
    'under_review': 'bg-yellow-100 text-yellow-800',
    'needs_clarification': 'bg-orange-100 text-orange-800',
    'in_progress': 'bg-purple-100 text-purple-800',
    'response_prepared': 'bg-teal-100 text-teal-800',
    'completed': 'bg-green-100 text-green-800',
    'rejected': 'bg-red-100 text-red-800',
    'withdrawn': 'bg-gray-100 text-gray-800'
  }
  return map[status] || 'bg-gray-100 text-gray-800'
}

function getStatusBadgeStyle(status) {
  const map = {
    'new': { bg: '#e0f2fe', color: '#0369a1' },
    'under_review': { bg: '#fef08a', color: '#a16207' },
    'needs_clarification': { bg: '#ffedd5', color: '#c2410c' },
    'in_progress': { bg: '#f3e8ff', color: '#7e22ce' },
    'response_prepared': { bg: '#ccfbf1', color: '#0f766e' },
    'completed': { bg: '#dcfce7', color: '#15803d' },
    'rejected': { bg: '#fee2e2', color: '#b91c1c' },
    'withdrawn': { bg: '#f3f4f6', color: '#374151' }
  }
  const style = map[status] || map['new']
  return `background-color: ${style.bg}; color: ${style.color}; padding: 4px 8px; border-radius: 4px; font-size: 12px; font-weight: 600; white-space: nowrap;`
}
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
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px;">
            <h2 style="font-size: 24px;">Мои обращения</h2>
            <router-link to="/appeals/create" class="btn btn-primary">Новое обращение</router-link>
          </div>

          <div v-if="store.loading" style="text-align: center; padding: 40px;">
            <div class="spinner"></div> Загрузка...
          </div>
          
          <div v-else-if="store.error" class="info-card" style="color: red; padding: 20px;">
            {{ store.error }}
          </div>

          <div v-else-if="store.appeals.length === 0" style="text-align: center; padding: 60px; background: white; border-radius: 8px; border: 1px dashed var(--border-color);">
            <svg viewBox="0 0 24 24" fill="none" stroke="var(--text-gray)" stroke-width="1" width="48" height="48" style="margin-bottom: 16px;"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>
            <h3 style="margin-bottom: 8px;">Нет обращений</h3>
            <p style="color: var(--text-gray); margin-bottom: 24px;">Вы еще не подавали обращений в администрацию.</p>
            <router-link to="/appeals/create" class="btn btn-primary">Подать первое обращение</router-link>
          </div>

          <div v-else class="docs-list">
            <div 
              v-for="appeal in store.appeals" 
              :key="appeal.id" 
              class="doc-row" 
              style="display: flex; align-items: center; gap: 16px; padding: 20px; background: white; border: 1px solid var(--border-color); border-radius: 8px; margin-bottom: 16px; cursor: pointer; transition: all 0.2s;"
              @click="router.push(`/appeals/${appeal.id}`)"
            >
              <div style="flex-grow: 1;">
                <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 8px;">
                  <h3 style="font-size: 16px; margin: 0; padding-right: 16px; line-height: 1.4;">{{ appeal.title }}</h3>
                  <span :style="getStatusBadgeStyle(appeal.status)">{{ appeal.status_display }}</span>
                </div>
                <div style="display: flex; gap: 16px; font-size: 13px; color: var(--text-gray);">
                  <span>№ {{ appeal.id }}</span>
                  <span>{{ new Date(appeal.created_at).toLocaleDateString() }}</span>
                  <span v-if="appeal.category_name">{{ appeal.category_name }}</span>
                </div>
              </div>
              <div>
                <svg viewBox="0 0 24 24" fill="none" stroke="var(--text-gray)" stroke-width="2" width="20" height="20"><path d="M9 18l6-6-6-6"/></svg>
              </div>
            </div>
          </div>

          <!-- Pagination (Simple implementation) -->
          <div v-if="store.totalCount > 20" class="pagination" style="margin-top: 40px; display: flex; justify-content: center; gap: 8px;">
            <!-- Not fully implemented for brevity -->
            <button class="page-btn active">1</button>
          </div>
        </div>

      </div>
    </div>
  </section>
</template>

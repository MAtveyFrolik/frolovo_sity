<script setup>
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import ProfileSidebar from '../components/ProfileSidebar.vue'
import { useAppealsStore } from '../stores/appeals'
import { useCategoriesStore } from '../stores/categories'

const store = useAppealsStore()
const categoriesStore = useCategoriesStore()
const router = useRouter()

const filterStatus = ref('')
const filterCategory = ref('')

onMounted(() => {
  store.fetchAppeals()
  categoriesStore.fetchCategories()
})

function applyFilters() {
  store.fetchAppeals({
    status: filterStatus.value,
    category: filterCategory.value
  })
}

const getStatusBadgeStyle = (status) => {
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
  return `background-color: ${style.bg}; color: ${style.color}; padding: 4px 8px; border-radius: 4px; font-size: 12px; font-weight: 600; white-space: nowrap; display: inline-block;`
}
</script>

<template>
  <div class="page-header">
    <div class="container">
      <h1 class="page-title">Управление обращениями</h1>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="profile-layout" style="display: grid; grid-template-columns: 280px 1fr; gap: 32px; align-items: start;">
        
        <ProfileSidebar />

        <div class="profile-content">
          
          <div style="background: white; padding: 20px; border-radius: 8px; border: 1px solid var(--border-color); margin-bottom: 24px; display: flex; gap: 16px; align-items: flex-end; flex-wrap: wrap;">
            <div>
              <label style="display: block; margin-bottom: 8px; font-size: 14px;">Статус</label>
              <select v-model="filterStatus" class="form-control" style="padding: 8px 12px; border: 1px solid var(--border-color); border-radius: 4px; min-width: 200px;">
                <option value="">Все статусы</option>
                <option value="new">Новая</option>
                <option value="under_review">На рассмотрении</option>
                <option value="needs_clarification">Требуется уточнение</option>
                <option value="in_progress">В работе у исполнителя</option>
                <option value="response_prepared">Подготовлен ответ</option>
                <option value="completed">Закрыто</option>
                <option value="rejected">Отклонено</option>
              </select>
            </div>
            <div>
              <label style="display: block; margin-bottom: 8px; font-size: 14px;">Категория</label>
              <select v-model="filterCategory" class="form-control" style="padding: 8px 12px; border: 1px solid var(--border-color); border-radius: 4px; min-width: 200px;">
                <option value="">Все категории</option>
                <option v-for="cat in categoriesStore.categories" :key="cat.id" :value="cat.id">{{ cat.name }}</option>
              </select>
            </div>
            <button class="btn btn-primary" style="padding: 8px 16px;" @click="applyFilters">Применить</button>
          </div>

          <div v-if="store.loading" style="text-align: center; padding: 40px;">Загрузка...</div>
          
          <div v-else class="docs-list">
            <div style="margin-bottom: 16px; color: var(--text-gray); font-size: 14px;">
              Всего найдено: {{ store.totalCount }}
            </div>
            
            <div style="overflow-x: auto;">
              <table style="width: 100%; border-collapse: collapse; background: white; border-radius: 8px; overflow: hidden; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
                <thead style="background: #f8fafc; border-bottom: 1px solid var(--border-color);">
                  <tr>
                    <th style="padding: 12px 16px; text-align: left; font-weight: 500; color: var(--text-gray);">ID</th>
                    <th style="padding: 12px 16px; text-align: left; font-weight: 500; color: var(--text-gray);">Дата</th>
                    <th style="padding: 12px 16px; text-align: left; font-weight: 500; color: var(--text-gray);">Заявитель</th>
                    <th style="padding: 12px 16px; text-align: left; font-weight: 500; color: var(--text-gray);">Тема</th>
                    <th style="padding: 12px 16px; text-align: left; font-weight: 500; color: var(--text-gray);">Категория</th>
                    <th style="padding: 12px 16px; text-align: left; font-weight: 500; color: var(--text-gray);">Статус</th>
                    <th style="padding: 12px 16px; text-align: center; font-weight: 500; color: var(--text-gray);">Действия</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="appeal in store.appeals" :key="appeal.id" style="border-bottom: 1px solid var(--border-color); transition: background 0.2s;" class="hover:bg-gray-50">
                    <td style="padding: 16px;">{{ appeal.id }}</td>
                    <td style="padding: 16px; white-space: nowrap;">{{ new Date(appeal.created_at).toLocaleDateString() }}</td>
                    <td style="padding: 16px;">{{ appeal.user_name }}</td>
                    <td style="padding: 16px; max-width: 250px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">{{ appeal.title }}</td>
                    <td style="padding: 16px;">{{ appeal.category_name }}</td>
                    <td style="padding: 16px;">
                      <span :style="getStatusBadgeStyle(appeal.status)">{{ appeal.status_display }}</span>
                    </td>
                    <td style="padding: 16px; text-align: center;">
                      <button class="btn btn-outline btn-sm" @click="router.push(`/admin/appeals/${appeal.id}`)">Открыть</button>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>

            <div v-if="store.appeals.length === 0" style="text-align: center; padding: 40px; background: white; border: 1px solid var(--border-color); border-top: none; border-radius: 0 0 8px 8px;">
              Обращений не найдено
            </div>
          </div>

        </div>
      </div>
    </div>
  </section>
</template>

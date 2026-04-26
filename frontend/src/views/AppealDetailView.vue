<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAppealsStore } from '../stores/appeals'
import { useAuthStore } from '../stores/auth'
import { useNotificationsStore } from '../stores/notifications'

const props = defineProps({
  id: String
})

const route = useRoute()
const router = useRouter()
const store = useAppealsStore()
const authStore = useAuthStore()
const notifications = useNotificationsStore()

const appealId = computed(() => props.id || route.params.id)

const newMessage = ref('')
const newStatus = ref('')
const statusComment = ref('')
const responseText = ref('')
const isFinalResponse = ref(true)

onMounted(async () => {
  await store.fetchAppeal(appealId.value)
  if (store.currentAppeal) {
    newStatus.value = store.currentAppeal.status
  }
})

const appeal = computed(() => store.currentAppeal)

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
  return `background-color: ${style.bg}; color: ${style.color}; padding: 4px 8px; border-radius: 4px; font-size: 13px; font-weight: 600; white-space: nowrap; display: inline-block;`
}

async function handleSendMessage() {
  if (!newMessage.value.trim()) return
  try {
    await store.sendMessage(appealId.value, newMessage.value)
    newMessage.value = ''
    notifications.showToast('Сообщение отправлено', 'success')
  } catch (e) {
    notifications.showToast('Ошибка при отправке сообщения', 'error')
  }
}

async function handleUpdateStatus() {
  try {
    await store.updateStatus(appealId.value, { 
      status: newStatus.value,
      comment: statusComment.value
    })
    statusComment.value = ''
    notifications.showToast('Статус обновлен', 'success')
  } catch (e) {
    notifications.showToast('Ошибка при обновлении статуса', 'error')
  }
}

async function handleAddResponse() {
  if (!responseText.value.trim()) {
    notifications.showToast('Введите текст ответа', 'error')
    return
  }
  try {
    await store.addResponse(appealId.value, { 
      response_text: responseText.value,
      is_final: isFinalResponse.value
    })
    notifications.showToast('Официальный ответ сохранен', 'success')
  } catch (e) {
    notifications.showToast('Ошибка при сохранении ответа', 'error')
  }
}

async function handleWithdraw() {
  if (!confirm('Вы уверены, что хотите отозвать обращение?')) return
  try {
    await store.withdrawAppeal(appealId.value)
    notifications.showToast('Обращение отозвано', 'success')
  } catch (e) {
    notifications.showToast('Ошибка при отзыве обращения', 'error')
  }
}
</script>

<template>
  <div class="page-header" style="padding: 24px 0 0 0; background: var(--bg-color);">
    <div class="container">
      <div class="breadcrumb" style="margin-bottom: 24px;">
        <router-link to="/">Главная</router-link>
        <span class="separator">/</span>
        <router-link v-if="authStore.isAdmin" to="/admin/appeals">Управление обращениями</router-link>
        <router-link v-else to="/appeals/my">Мои обращения</router-link>
        <span class="separator">/</span>
        <span class="current">Обращение №{{ appealId }}</span>
      </div>
    </div>
  </div>

  <section class="section" style="padding-top: 24px; background: var(--bg-color); min-height: 100vh;">
    <div class="container">
      
      <div v-if="store.loading && !appeal" style="text-align: center; padding: 60px;">Загрузка...</div>
      
      <div v-else-if="!appeal" style="text-align: center; padding: 60px;">Обращение не найдено</div>

      <div v-else style="display: grid; grid-template-columns: 1fr 350px; gap: 24px; align-items: start;">
        
        <!-- Main Content (Left) -->
        <div style="display: flex; flex-direction: column; gap: 24px;">
          
          <!-- Appeal Info -->
          <div style="background: white; border-radius: 8px; border: 1px solid var(--border-color); padding: 32px; box-shadow: 0 2px 4px rgba(0,0,0,0.02);">
            <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 24px;">
              <div>
                <h1 style="font-size: 24px; margin-bottom: 8px; line-height: 1.3;">{{ appeal.title }}</h1>
                <div style="color: var(--text-gray); font-size: 14px; display: flex; gap: 16px;">
                  <span>№ {{ appeal.id }}</span>
                  <span>{{ new Date(appeal.created_at).toLocaleString() }}</span>
                  <span>{{ appeal.category_name }}</span>
                </div>
              </div>
              <span :style="getStatusBadgeStyle(appeal.status)">{{ appeal.status_display }}</span>
            </div>

            <div style="font-size: 16px; line-height: 1.6; color: var(--text-color); margin-bottom: 24px; white-space: pre-wrap;">{{ appeal.content }}</div>

            <!-- Attachments -->
            <div v-if="appeal.attachments && appeal.attachments.length > 0" style="margin-top: 24px; padding-top: 24px; border-top: 1px solid var(--border-color);">
              <h3 style="font-size: 16px; margin-bottom: 12px;">Прикрепленные файлы</h3>
              <div style="display: flex; flex-wrap: wrap; gap: 12px;">
                <a v-for="file in appeal.attachments" :key="file.id" :href="file.file_url" target="_blank" style="display: flex; align-items: center; gap: 8px; padding: 8px 12px; background: rgba(15,59,108,0.05); border-radius: 4px; color: var(--primary); text-decoration: none; font-size: 14px; font-weight: 500;">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="16" height="16"><path d="M21.44 11.05l-9.19 9.19a6 6 0 0 1-8.49-8.49l9.19-9.19a4 4 0 0 1 5.66 5.66l-9.2 9.19a2 2 0 0 1-2.83-2.83l8.49-8.48"/></svg>
                  {{ file.file_name }}
                </a>
              </div>
            </div>
          </div>

          <!-- Official Response -->
          <div v-if="appeal.response_text" style="background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 8px; padding: 32px;">
            <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 16px; color: #166534;">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="24" height="24"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
              <h3 style="font-size: 18px; margin: 0;">Официальный ответ администрации</h3>
            </div>
            <div style="font-size: 15px; line-height: 1.6; color: #14532d; white-space: pre-wrap;">{{ appeal.response_text }}</div>
            <div style="margin-top: 16px; font-size: 13px; color: #166534; opacity: 0.8;">
              Опубликовано: {{ new Date(appeal.responded_at).toLocaleString() }}
            </div>
          </div>

          <!-- Chat / Messages -->
          <div style="background: white; border-radius: 8px; border: 1px solid var(--border-color); box-shadow: 0 2px 4px rgba(0,0,0,0.02); display: flex; flex-direction: column; overflow: hidden;">
            <div style="padding: 16px 24px; border-bottom: 1px solid var(--border-color); background: #f8fafc;">
              <h3 style="font-size: 16px; margin: 0;">Обсуждение и уточнения</h3>
            </div>
            
            <div style="padding: 24px; max-height: 400px; overflow-y: auto; display: flex; flex-direction: column; gap: 16px;">
              <div v-if="!appeal.messages || appeal.messages.length === 0" style="text-align: center; color: var(--text-gray); padding: 20px 0;">
                Сообщений пока нет
              </div>
              
              <div v-for="msg in appeal.messages" :key="msg.id" style="display: flex; flex-direction: column; max-width: 80%;" :style="msg.sender === authStore.user?.id ? 'align-self: flex-end;' : 'align-self: flex-start;'">
                <div style="font-size: 12px; color: var(--text-gray); margin-bottom: 4px; display: flex; gap: 8px;" :style="msg.sender === authStore.user?.id ? 'justify-content: flex-end;' : ''">
                  <span style="font-weight: 500;">{{ msg.sender_name }}</span>
                  <span v-if="msg.sender_role === 'admin' || msg.sender_role === 'moderator'" style="color: var(--primary);">(Администрация)</span>
                  <span>{{ new Date(msg.created_at).toLocaleTimeString() }}</span>
                </div>
                <div style="padding: 12px 16px; border-radius: 8px; font-size: 14px; line-height: 1.5;" :style="msg.sender === authStore.user?.id ? 'background: var(--primary); color: white; border-bottom-right-radius: 0;' : 'background: #f1f5f9; color: var(--text-color); border-bottom-left-radius: 0;'">
                  {{ msg.content }}
                </div>
              </div>
            </div>

            <div style="padding: 16px 24px; border-top: 1px solid var(--border-color); background: #f8fafc;">
              <form @submit.prevent="handleSendMessage" style="display: flex; gap: 12px;">
                <input type="text" v-model="newMessage" placeholder="Написать сообщение..." class="form-control" style="flex-grow: 1; padding: 12px; border: 1px solid var(--border-color); border-radius: 4px;">
                <button type="submit" class="btn btn-primary" :disabled="!newMessage.trim()">Отправить</button>
              </form>
            </div>
          </div>

        </div>

        <!-- Sidebar (Right) -->
        <div style="display: flex; flex-direction: column; gap: 24px;">
          
          <!-- Author info -->
          <div style="background: white; border-radius: 8px; border: 1px solid var(--border-color); padding: 24px;">
            <h3 style="font-size: 16px; margin-bottom: 16px; border-bottom: 1px solid var(--border-color); padding-bottom: 8px;">Заявитель</h3>
            <div style="font-weight: 500; margin-bottom: 4px;">{{ appeal.user_name }}</div>
            <div style="color: var(--text-gray); font-size: 14px; margin-bottom: 4px;" v-if="appeal.user">{{ appeal.user.email }}</div>
            <div style="color: var(--text-gray); font-size: 14px; margin-bottom: 4px;" v-else>{{ appeal.author_email }}</div>
            <div style="color: var(--text-gray); font-size: 14px;" v-if="appeal.author_phone">{{ appeal.author_phone }}</div>
            
            <div v-if="appeal.assigned_to_name" style="margin-top: 16px; padding-top: 16px; border-top: 1px dashed var(--border-color);">
              <div style="font-size: 12px; color: var(--text-gray); margin-bottom: 4px;">Исполнитель:</div>
              <div style="font-weight: 500;">{{ appeal.assigned_to_name }}</div>
            </div>
          </div>

          <!-- Admin actions -->
          <div v-if="authStore.isAdmin" style="background: white; border-radius: 8px; border: 1px solid var(--border-color); padding: 24px;">
            <h3 style="font-size: 16px; margin-bottom: 16px; border-bottom: 1px solid var(--border-color); padding-bottom: 8px;">Управление (Админ)</h3>
            
            <form @submit.prevent="handleUpdateStatus" style="margin-bottom: 24px;">
              <label style="display: block; margin-bottom: 8px; font-size: 14px; font-weight: 500;">Изменить статус</label>
              <select v-model="newStatus" class="form-control" style="width: 100%; padding: 8px; margin-bottom: 8px; border: 1px solid var(--border-color); border-radius: 4px;">
                <option value="new">Новая</option>
                <option value="under_review">На рассмотрении</option>
                <option value="needs_clarification">Требуется уточнение</option>
                <option value="in_progress">В работе у исполнителя</option>
                <option value="response_prepared">Подготовлен ответ</option>
                <option value="completed">Закрыто</option>
                <option value="rejected">Отклонено</option>
              </select>
              <input type="text" v-model="statusComment" placeholder="Комментарий к статусу..." class="form-control" style="width: 100%; padding: 8px; margin-bottom: 8px; border: 1px solid var(--border-color); border-radius: 4px; font-size: 13px;">
              <button type="submit" class="btn btn-outline btn-sm" style="width: 100%; justify-content: center;">Обновить статус</button>
            </form>

            <form @submit.prevent="handleAddResponse" style="padding-top: 16px; border-top: 1px solid var(--border-color);">
              <label style="display: block; margin-bottom: 8px; font-size: 14px; font-weight: 500;">Официальный ответ</label>
              <textarea v-model="responseText" class="form-control" placeholder="Текст ответа..." style="width: 100%; padding: 8px; border: 1px solid var(--border-color); border-radius: 4px; min-height: 100px; resize: vertical; margin-bottom: 8px; font-size: 13px;"></textarea>
              <label style="display: flex; align-items: center; gap: 8px; font-size: 13px; margin-bottom: 12px; cursor: pointer;">
                <input type="checkbox" v-model="isFinalResponse"> Закрыть обращение (Статус: Выполнено)
              </label>
              <button type="submit" class="btn btn-primary btn-sm" style="width: 100%; justify-content: center;">Опубликовать ответ</button>
            </form>
          </div>

          <!-- User actions -->
          <div v-if="!authStore.isAdmin && appeal.can_be_withdrawn" style="background: white; border-radius: 8px; border: 1px solid var(--border-color); padding: 24px;">
            <button @click="handleWithdraw" class="btn btn-outline" style="width: 100%; justify-content: center; color: #dc2626; border-color: #fca5a5;">Отозвать обращение</button>
            <p style="font-size: 12px; color: var(--text-gray); margin-top: 8px; text-align: center;">Вы можете отозвать обращение, пока оно не передано в работу.</p>
          </div>

          <!-- Status History Log -->
          <div style="background: white; border-radius: 8px; border: 1px solid var(--border-color); padding: 24px;">
            <h3 style="font-size: 16px; margin-bottom: 16px; border-bottom: 1px solid var(--border-color); padding-bottom: 8px;">История статусов</h3>
            <div style="display: flex; flex-direction: column; gap: 16px;">
              <div v-for="log in appeal.status_logs" :key="log.id" style="position: relative; padding-left: 20px; border-left: 2px solid #e2e8f0;">
                <div style="position: absolute; left: -5px; top: 4px; width: 8px; height: 8px; border-radius: 50%; background: var(--primary);"></div>
                <div style="font-size: 13px; font-weight: 500; margin-bottom: 2px;">{{ log.new_status }}</div>
                <div style="font-size: 11px; color: var(--text-gray); margin-bottom: 4px;">{{ new Date(log.created_at).toLocaleString() }} • {{ log.changed_by_name || 'Система' }}</div>
                <div v-if="log.comment" style="font-size: 13px; color: var(--text-color);">{{ log.comment }}</div>
              </div>
            </div>
          </div>

        </div>

      </div>
    </div>
  </section>
</template>

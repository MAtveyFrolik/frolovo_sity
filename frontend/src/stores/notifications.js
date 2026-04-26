import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { notificationsAPI } from '../api/categories'

export const useNotificationsStore = defineStore('notifications', () => {
  const notifications = ref([])
  const toasts = ref([])
  let toastId = 0

  const unreadCount = computed(() => notifications.value.filter(n => !n.is_read).length)

  async function fetchNotifications() {
    try {
      const response = await notificationsAPI.getAll()
      notifications.value = response.data.results || response.data
    } catch (e) {
      console.error('Ошибка загрузки уведомлений:', e)
    }
  }

  async function markRead(id) {
    try {
      await notificationsAPI.markRead(id)
      const n = notifications.value.find(x => x.id === id)
      if (n) n.is_read = true
    } catch (e) {
      console.error('Ошибка:', e)
    }
  }

  async function markAllRead() {
    try {
      await notificationsAPI.markAllRead()
      notifications.value.forEach(n => { n.is_read = true })
    } catch (e) {
      console.error('Ошибка:', e)
    }
  }

  function showToast(message, type = 'info') {
    const id = ++toastId
    toasts.value.push({ id, message, type })
    setTimeout(() => {
      toasts.value = toasts.value.filter(t => t.id !== id)
    }, 4000)
  }

  return {
    notifications, toasts, unreadCount,
    fetchNotifications, markRead, markAllRead, showToast,
  }
})

import { defineStore } from 'pinia'
import { ref } from 'vue'
import { appealsAPI } from '../api/appeals'

export const useAppealsStore = defineStore('appeals', () => {
  const appeals = ref([])
  const currentAppeal = ref(null)
  const totalCount = ref(0)
  const currentPage = ref(1)
  const loading = ref(false)
  const error = ref(null)

  async function fetchAppeals(params = {}) {
    loading.value = true
    error.value = null
    try {
      const response = await appealsAPI.getAll({ page: currentPage.value, ...params })
      appeals.value = response.data.results
      totalCount.value = response.data.count
    } catch (e) {
      error.value = e.response?.data?.detail || 'Ошибка загрузки обращений'
    } finally {
      loading.value = false
    }
  }

  async function fetchMyAppeals(params = {}) {
    loading.value = true
    error.value = null
    try {
      const response = await appealsAPI.getMy({ page: currentPage.value, ...params })
      appeals.value = response.data.results
      totalCount.value = response.data.count
    } catch (e) {
      error.value = e.response?.data?.detail || 'Ошибка загрузки обращений'
    } finally {
      loading.value = false
    }
  }

  async function fetchAppeal(id) {
    loading.value = true
    error.value = null
    try {
      const response = await appealsAPI.getById(id)
      currentAppeal.value = response.data
    } catch (e) {
      error.value = e.response?.data?.detail || 'Ошибка загрузки обращения'
    } finally {
      loading.value = false
    }
  }

  async function createAppeal(formData) {
    loading.value = true
    error.value = null
    try {
      const response = await appealsAPI.create(formData)
      return response.data
    } catch (e) {
      error.value = e.response?.data || 'Ошибка создания обращения'
      throw e
    } finally {
      loading.value = false
    }
  }

  async function updateStatus(id, data) {
    try {
      const response = await appealsAPI.updateStatus(id, data)
      currentAppeal.value = response.data
      return response.data
    } catch (e) {
      error.value = e.response?.data?.detail || 'Ошибка обновления статуса'
      throw e
    }
  }

  async function addResponse(id, data) {
    try {
      const response = await appealsAPI.addResponse(id, data)
      currentAppeal.value = response.data
      return response.data
    } catch (e) {
      error.value = e.response?.data?.detail || 'Ошибка отправки ответа'
      throw e
    }
  }

  async function withdrawAppeal(id) {
    try {
      await appealsAPI.delete(id)
      if (currentAppeal.value?.id === id) {
        currentAppeal.value.status = 'withdrawn'
      }
    } catch (e) {
      error.value = e.response?.data?.detail || 'Ошибка отзыва обращения'
      throw e
    }
  }

  async function sendMessage(id, content) {
    try {
      const response = await appealsAPI.sendMessage(id, content)
      if (currentAppeal.value?.id === id) {
        currentAppeal.value.messages.push(response.data)
      }
      return response.data
    } catch (e) {
      error.value = e.response?.data?.detail || 'Ошибка отправки сообщения'
      throw e
    }
  }

  return {
    appeals, currentAppeal, totalCount, currentPage, loading, error,
    fetchAppeals, fetchMyAppeals, fetchAppeal, createAppeal,
    updateStatus, addResponse, withdrawAppeal, sendMessage,
  }
})

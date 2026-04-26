import { defineStore } from 'pinia'
import { ref } from 'vue'
import { categoriesAPI } from '../api/categories'

export const useCategoriesStore = defineStore('categories', () => {
  const categories = ref([])
  const loaded = ref(false)

  async function fetchCategories() {
    if (loaded.value) return
    try {
      const response = await categoriesAPI.getAll()
      categories.value = response.data
      loaded.value = true
    } catch (e) {
      console.error('Ошибка загрузки категорий:', e)
    }
  }

  return { categories, loaded, fetchCategories }
})

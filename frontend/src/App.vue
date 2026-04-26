<script setup>
import { RouterView } from 'vue-router'
import AppHeader from './components/AppHeader.vue'
import AppFooter from './components/AppFooter.vue'
import MobileMenu from './components/MobileMenu.vue'
import FloatingActions from './components/FloatingActions.vue'
import NotificationToast from './components/NotificationToast.vue'
import { useAuthStore } from './stores/auth'
import { onMounted } from 'vue'

const authStore = useAuthStore()

onMounted(() => {
  authStore.init()
})
</script>

<template>
  <AppHeader />
  
  <main style="min-height: calc(100vh - 400px);">
    <RouterView />
  </main>

  <AppFooter />
  <MobileMenu />
  <FloatingActions />
  <NotificationToast />
</template>

<script setup>
import { useAuthStore } from '../stores/auth'
import { useRouter } from 'vue-router'

const authStore = useAuthStore()
const router = useRouter()

function logout() {
  authStore.logout()
  router.push('/')
}
</script>

<template>
  <div class="profile-sidebar">
    <div class="user-info">
      <div class="user-avatar">
        {{ authStore.userName.charAt(0).toUpperCase() }}
      </div>
      <div>
        <div class="user-name">{{ authStore.userName }}</div>
        <div class="user-role">{{ authStore.user?.email }}</div>
      </div>
    </div>
    
    <nav class="sidebar-nav">
      <router-link to="/profile" class="sidebar-link" active-class="active" exact>
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
        Мой профиль
      </router-link>
      
      <router-link to="/appeals/my" class="sidebar-link" active-class="active" v-if="!authStore.isAdmin">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>
        Мои обращения
      </router-link>

      <router-link to="/admin/appeals" class="sidebar-link" active-class="active" v-if="authStore.isAdmin">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>
        Управление обращениями
      </router-link>
      
      <a href="#" class="sidebar-link" @click.prevent="logout">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>
        Выйти
      </a>
    </nav>
  </div>
</template>

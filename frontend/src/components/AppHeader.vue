<script setup>
import { useAuthStore } from '../stores/auth'
const authStore = useAuthStore()

function openMobileMenu() {
  const overlay = document.querySelector('.mobile-menu-overlay');
  if (overlay) {
    overlay.classList.add('active');
    document.body.style.overflow = 'hidden';
  }
}
</script>

<template>
  <header>
    <router-link to="/" class="logo">
      <img src="../assets/images/logo.png" alt="Герб Фролово" style="width: 32px; height: 32px; object-fit: contain;" />
      ФРОЛОВО
    </router-link>
    <button class="icon-btn mobile-menu-btn mobile-only flex" style="display: none;" @click="openMobileMenu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
    </button>
    <nav class="main-nav">
      <router-link to="/about" active-class="active">О городе</router-link>
      <router-link to="/events" active-class="active">События</router-link>
      <router-link to="/attractions" active-class="active">Достопримечательности</router-link>
      <router-link to="/enterprises" active-class="active">Предприятия</router-link>
      <router-link to="/documents" active-class="active">Документы</router-link>
      <router-link to="/news" active-class="active">Информация</router-link>
      <router-link to="/appeals/create" active-class="active">Обратная связь</router-link>
    </nav>
    <div class="header-actions">
      <button class="icon-btn">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><path d="M21 21l-4.35-4.35"/></svg>
      </button>
      <button class="icon-btn">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>
      </button>
      <router-link to="/profile" class="icon-btn" :style="authStore.isAuthenticated ? 'color: var(--primary);' : ''">
        <svg v-if="!authStore.isAuthenticated" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
        <svg v-else viewBox="0 0 24 24" fill="currentColor" stroke="none" stroke-width="2"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 3c1.66 0 3 1.34 3 3s-1.34 3-3 3-3-1.34-3-3 1.34-3 3-3zm0 14.2c-2.5 0-4.71-1.28-6-3.22.03-1.99 4-3.08 6-3.08 1.99 0 5.97 1.09 6 3.08-1.29 1.94-3.5 3.22-6 3.22z"/></svg>
      </router-link>
    </div>
  </header>
</template>

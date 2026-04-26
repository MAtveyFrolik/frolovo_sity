<script setup>
function closeMobileMenu() {
  const overlay = document.querySelector('.mobile-menu-overlay');
  if (overlay) {
    overlay.classList.remove('active');
    document.body.style.overflow = '';
  }
}
</script>

<template>
  <div class="mobile-menu-overlay">
    <div class="mobile-menu-header">
      <router-link to="/" class="logo" @click="closeMobileMenu">
        <img src="../assets/images/logo.png" alt="Герб Фролово" style="width: 32px; height: 32px; object-fit: contain;" />
        ФРОЛОВО
      </router-link>
      <button class="icon-btn mobile-menu-close" @click="closeMobileMenu">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
      </button>
    </div>
    <nav class="mobile-nav">
      <router-link to="/about" active-class="active" @click="closeMobileMenu">О городе</router-link>
      <router-link to="/events" active-class="active" @click="closeMobileMenu">События</router-link>
      <router-link to="/attractions" active-class="active" @click="closeMobileMenu">Достопримечательности</router-link>
      <router-link to="/enterprises" active-class="active" @click="closeMobileMenu">Предприятия</router-link>
      <router-link to="/documents" active-class="active" @click="closeMobileMenu">Документы</router-link>
      <router-link to="/news" active-class="active" @click="closeMobileMenu">Информация</router-link>
      <router-link to="/appeals/create" active-class="active" @click="closeMobileMenu">Обратная связь</router-link>
      <router-link to="/profile" active-class="active" @click="closeMobileMenu">Личный кабинет</router-link>
    </nav>
  </div>
</template>

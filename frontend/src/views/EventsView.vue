<script setup>
import EventCard from '../components/EventCard.vue'

import imgEvent1 from '../assets/images/event1.jpg'
import imgEvent2 from '../assets/images/event2.jpg'
import imgEvent3 from '../assets/images/event3.jpg'
</script>

<template>
  <div class="page-header">
    <div class="container">
      <h1 class="page-title">Афиша событий</h1>
      <div class="breadcrumb">
        <router-link to="/">Главная</router-link>
        <span class="separator">/</span>
        <span class="current">События</span>
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <!-- Filters (visual only for template) -->
      <div class="filters" style="display: flex; gap: 12px; margin-bottom: 32px; flex-wrap: wrap;">
        <button class="btn btn-primary" style="padding: 8px 16px;">Все</button>
        <button class="btn btn-outline" style="padding: 8px 16px;">Праздники</button>
        <button class="btn btn-outline" style="padding: 8px 16px;">Спорт</button>
        <button class="btn btn-outline" style="padding: 8px 16px;">Культура</button>
        <button class="btn btn-outline" style="padding: 8px 16px;">Для детей</button>
      </div>

      <div class="grid grid-3">
        <EventCard 
          :image="imgEvent1"
          category="Праздник"
          date="12 Июня"
          title="День города Фролово"
          description="Масштабные праздничные гуляния, концерт на главной площади и салют."
          time="10:00 - 22:00"
          location="Центральная площадь"
        />
        <EventCard 
          :image="imgEvent2"
          category="Спорт"
          date="15 Июня"
          title="Городской марафон"
          description="Спортивное соревнование для всех желающих. Дистанции на 5 и 10 км."
          time="09:00"
          location="Городской парк"
        />
        <EventCard 
          :image="imgEvent3"
          category="Культура"
          date="20 Июня"
          title="Выставка местных художников"
          description="Экспозиция работ талантливых жителей нашего города."
          time="12:00 - 18:00"
          location="Дом культуры"
        />
        <EventCard 
          :image="imgEvent1"
          category="Для детей"
          date="25 Июня"
          title="Детский театральный фестиваль"
          description="Спектакли от детских театральных студий города и области."
          time="14:00 - 18:00"
          location="Театр"
        />
        <EventCard 
          :image="imgEvent2"
          category="Спорт"
          date="02 Июля"
          title="Турнир по мини-футболу"
          description="Городские соревнования среди дворовых команд."
          time="10:00"
          location="Стадион"
        />
        <EventCard 
          :image="imgEvent3"
          category="Праздник"
          date="08 Июля"
          title="День семьи, любви и верности"
          description="Праздничная программа и чествование юбиляров семейной жизни."
          time="17:00"
          location="У часовни"
        />
      </div>

      <!-- Pagination -->
      <div class="pagination" style="margin-top: 40px;">
        <button class="page-btn">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M15 18l-6-6 6-6"/></svg>
        </button>
        <button class="page-btn active">1</button>
        <button class="page-btn">2</button>
        <button class="page-btn">3</button>
        <button class="page-btn">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 18l6-6-6-6"/></svg>
        </button>
      </div>
    </div>
  </section>
</template>

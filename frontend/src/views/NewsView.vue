<script setup>
import EventCard from '../components/EventCard.vue'

import imgEvent1 from '../assets/images/news1.jpg'
import imgEvent2 from '../assets/images/news2.jpg'
import imgEvent3 from '../assets/images/news3.jpg'
</script>

<template>
  <div class="page-header">
    <div class="container">
      <h1 class="page-title">Информация и новости</h1>
      <div class="breadcrumb">
        <router-link to="/">Главная</router-link>
        <span class="separator">/</span>
        <span class="current">Информация</span>
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="grid grid-3">
        <EventCard 
          :image="imgEvent1"
          category="Город"
          date="25 Мая 2024"
          title="Началось благоустройство центрального парка"
          description="В рамках программы комфортной городской среды стартовали работы по реконструкции."
        />
        <EventCard 
          :image="imgEvent2"
          category="Общество"
          date="22 Мая 2024"
          title="Награждение отличников учебы"
          description="Глава города вручил грамоты и ценные подарки лучшим выпускникам школ."
        />
        <EventCard 
          :image="imgEvent3"
          category="ЖКХ"
          date="20 Мая 2024"
          title="Завершение отопительного сезона"
          description="В связи с установлением стабильной теплой погоды, подача тепла прекращается."
        />
        <EventCard 
          :image="imgEvent2"
          category="Спорт"
          date="18 Мая 2024"
          title="Открытие новой спортивной площадки"
          description="Во дворе дома №15 по ул. Ленина появилась современная площадка для воркаута."
        />
        <EventCard 
          :image="imgEvent1"
          category="Экономика"
          date="15 Мая 2024"
          title="Город получил грант на развитие"
          description="Проект благоустройства набережной победил во всероссийском конкурсе."
        />
        <EventCard 
          :image="imgEvent3"
          category="Культура"
          date="12 Мая 2024"
          title="Выставка краеведческого музея"
          description="Новая экспозиция рассказывает об истории казачества в нашем регионе."
        />
      </div>

      <!-- Pagination -->
      <div class="pagination" style="margin-top: 40px; display: flex; justify-content: center; gap: 8px;">
        <button class="page-btn" style="width: 40px; height: 40px; border-radius: 4px; border: 1px solid var(--border-color); background: white; cursor: pointer; display: flex; align-items: center; justify-content: center;">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><path d="M15 18l-6-6 6-6"/></svg>
        </button>
        <button class="page-btn active" style="width: 40px; height: 40px; border-radius: 4px; border: 1px solid var(--primary); background: var(--primary); color: white; cursor: pointer; font-weight: 500;">1</button>
        <button class="page-btn" style="width: 40px; height: 40px; border-radius: 4px; border: 1px solid var(--border-color); background: white; cursor: pointer; font-weight: 500;">2</button>
        <button class="page-btn" style="width: 40px; height: 40px; border-radius: 4px; border: 1px solid var(--border-color); background: white; cursor: pointer; font-weight: 500;">3</button>
        <button class="page-btn" style="width: 40px; height: 40px; border-radius: 4px; border: 1px solid var(--border-color); background: white; cursor: pointer; display: flex; align-items: center; justify-content: center;">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><path d="M9 18l6-6-6-6"/></svg>
        </button>
      </div>
    </div>
  </section>
</template>

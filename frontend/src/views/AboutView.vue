<script setup>
import imgEvent1 from '../assets/images/about.jpg'
import imgEvent2 from '../assets/images/hero.jpg'
</script>

<template>
  <div class="page-header">
    <div class="container">
      <h1 class="page-title">О городе</h1>
      <div class="breadcrumb">
        <router-link to="/">Главная</router-link>
        <span class="separator">/</span>
        <span class="current">О городе</span>
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="grid grid-2" style="align-items: center; margin-bottom: 60px;">
        <div>
          <h2 style="font-size: 28px; margin-bottom: 24px; color: var(--text-color);">История Фролово</h2>
          <p style="color: var(--text-gray); margin-bottom: 16px; line-height: 1.8;">
            Фролово был основан в 1859 году в связи со строительством Грязе-Царицынской железной дороги. Первоначально это был небольшой хутор Лыжинский, который со временем вырос в крупный промышленный и транспортный узел.
          </p>
          <p style="color: var(--text-gray); line-height: 1.8;">
            Статус города Фролово получил в 1936 году. Сегодня это современный, развивающийся город с богатыми традициями и значительным экономическим потенциалом.
          </p>
        </div>
        <div>
          <img :src="imgEvent1" alt="История города" style="width: 100%; border-radius: 8px; box-shadow: 0 4px 20px rgba(0,0,0,0.1);">
        </div>
      </div>

      <div class="grid grid-2" style="align-items: center;">
        <div style="order: 2;">
          <h2 style="font-size: 28px; margin-bottom: 24px; color: var(--text-color);">Современность</h2>
          <p style="color: var(--text-gray); margin-bottom: 16px; line-height: 1.8;">
            В настоящее время Фролово — это город с развитой инфраструктурой, комфортный для проживания. Активно благоустраиваются парки, скверы и дворовые территории.
          </p>
          <p style="color: var(--text-gray); line-height: 1.8;">
            Экономику города определяют предприятия нефтегазодобывающей, сталелитейной промышленности и сельского хозяйства.
          </p>
        </div>
        <div style="order: 1;">
          <img :src="imgEvent2" alt="Современный город" style="width: 100%; border-radius: 8px; box-shadow: 0 4px 20px rgba(0,0,0,0.1);">
        </div>
      </div>
    </div>
  </section>

  <section class="section" style="background: var(--bg-color);">
    <div class="container">
      <h2 class="section-title" style="text-align: center;">Город в цифрах</h2>
      <div class="grid grid-4" style="margin-top: 40px; text-align: center;">
        <div style="background: white; padding: 32px 24px; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.05);">
          <div style="font-size: 40px; font-weight: 700; color: var(--primary); margin-bottom: 8px;">1859</div>
          <div style="color: var(--text-gray);">Год основания</div>
        </div>
        <div style="background: white; padding: 32px 24px; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.05);">
          <div style="font-size: 40px; font-weight: 700; color: var(--primary); margin-bottom: 8px;">36k</div>
          <div style="color: var(--text-gray);">Жителей</div>
        </div>
        <div style="background: white; padding: 32px 24px; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.05);">
          <div style="font-size: 40px; font-weight: 700; color: var(--primary); margin-bottom: 8px;">58</div>
          <div style="color: var(--text-gray);">Кв. км площадь</div>
        </div>
        <div style="background: white; padding: 32px 24px; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.05);">
          <div style="font-size: 40px; font-weight: 700; color: var(--primary); margin-bottom: 8px;">>15</div>
          <div style="color: var(--text-gray);">Крупных предприятий</div>
        </div>
      </div>
    </div>
  </section>
</template>

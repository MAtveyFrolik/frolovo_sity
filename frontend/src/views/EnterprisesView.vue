<script setup>
import imgEvent1 from '../assets/images/event1.jpg'
import imgEvent2 from '../assets/images/event2.jpg'
</script>

<template>
  <div class="page-header">
    <div class="container">
      <h1 class="page-title">Предприятия</h1>
      <div class="breadcrumb">
        <router-link to="/">Главная</router-link>
        <span class="separator">/</span>
        <span class="current">Предприятия</span>
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <p style="color: var(--text-gray); margin-bottom: 40px; font-size: 18px; max-width: 800px;">
        Фролово обладает значительным промышленным потенциалом. В городе успешно работают предприятия 
        различных отраслей, обеспечивающие рабочие места и поступления в бюджет.
      </p>

      <div class="grid grid-2" style="gap: 40px;">
        <div class="event-card" style="display: flex; flex-direction: column;">
          <div class="event-image" style="height: 250px;">
            <img :src="imgEvent1" alt="Сталелитейный завод">
            <div class="event-category">Металлургия</div>
          </div>
          <div class="event-content" style="flex-grow: 1;">
            <h3 class="event-title" style="font-size: 22px;">ЗАО «Фроловский электросталеплавильный завод»</h3>
            <p class="event-desc">
              Одно из градообразующих предприятий города. Специализируется на выпуске стальной заготовки 
              и сортового проката. Продукция завода поставляется на рынки России и стран СНГ.
            </p>
            <div style="margin-top: 16px; padding-top: 16px; border-top: 1px solid var(--border-color); font-size: 14px;">
              <strong>Сотрудников:</strong> более 800 чел.<br>
              <strong>Основан:</strong> 1999 год
            </div>
          </div>
        </div>

        <div class="event-card" style="display: flex; flex-direction: column;">
          <div class="event-image" style="height: 250px;">
            <img :src="imgEvent2" alt="Нефтегазовое предприятие">
            <div class="event-category">Нефтегаз</div>
          </div>
          <div class="event-content" style="flex-grow: 1;">
            <h3 class="event-title" style="font-size: 22px;">ООО «Фроловское нефтегазодобывающее управление»</h3>
            <p class="event-desc">
              Предприятие осуществляет разведку и добычу углеводородного сырья на территории области. 
              Вносит существенный вклад в социально-экономическое развитие региона.
            </p>
            <div style="margin-top: 16px; padding-top: 16px; border-top: 1px solid var(--border-color); font-size: 14px;">
              <strong>Сотрудников:</strong> более 500 чел.<br>
              <strong>Основан:</strong> 1949 год
            </div>
          </div>
        </div>

        <div class="event-card" style="display: flex; flex-direction: column;">
          <div class="event-image" style="height: 250px;">
            <img :src="imgEvent1" alt="Пищевая промышленность">
            <div class="event-category">Пищевая промышленность</div>
          </div>
          <div class="event-content" style="flex-grow: 1;">
            <h3 class="event-title" style="font-size: 22px;">ОАО «Фроловский элеватор»</h3>
            <p class="event-desc">
              Крупный комплекс по приемке, хранению и переработке зерновых и масличных культур. 
              Обеспечивает потребности сельского хозяйства региона в качественном хранении урожая.
            </p>
            <div style="margin-top: 16px; padding-top: 16px; border-top: 1px solid var(--border-color); font-size: 14px;">
              <strong>Сотрудников:</strong> более 150 чел.<br>
              <strong>Мощность хранения:</strong> 80 тыс. тонн
            </div>
          </div>
        </div>

        <div class="event-card" style="display: flex; flex-direction: column;">
          <div class="event-image" style="height: 250px;">
            <img :src="imgEvent2" alt="Легкая промышленность">
            <div class="event-category">Легкая промышленность</div>
          </div>
          <div class="event-content" style="flex-grow: 1;">
            <h3 class="event-title" style="font-size: 22px;">ООО «Фроловская швейная фабрика»</h3>
            <p class="event-desc">
              Производство специализированной одежды для различных отраслей промышленности, 
              а также повседневной одежды высокого качества.
            </p>
            <div style="margin-top: 16px; padding-top: 16px; border-top: 1px solid var(--border-color); font-size: 14px;">
              <strong>Сотрудников:</strong> более 200 чел.<br>
              <strong>Основан:</strong> 1965 год
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

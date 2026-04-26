<script setup>
import imgAttr1 from '../assets/images/attr_main.jpg'
import imgAttr2 from '../assets/images/attr_top.jpg'
import imgAttr3 from '../assets/images/attr_bl.jpg'
</script>

<template>
  <div class="page-header">
    <div class="container">
      <h1 class="page-title">Достопримечательности</h1>
      <div class="breadcrumb">
        <router-link to="/">Главная</router-link>
        <span class="separator">/</span>
        <span class="current">Достопримечательности</span>
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <p style="color: var(--text-gray); margin-bottom: 40px; font-size: 18px; max-width: 800px;">
        Фролово — город с интересной историей и уникальными памятными местами. 
        Приглашаем вас посетить наши главные достопримечательности, парки и музеи.
      </p>

      <div class="grid grid-2" style="gap: 40px;">
        <div class="event-card" style="display: flex; flex-direction: column;">
          <div class="event-image" style="height: 300px;">
            <img :src="imgAttr1" alt="Часовня Петра и Февронии">
          </div>
          <div class="event-content" style="flex-grow: 1; display: flex; flex-direction: column;">
            <h3 class="event-title" style="font-size: 24px; margin-bottom: 12px;">Часовня Петра и Февронии</h3>
            <p class="event-desc" style="flex-grow: 1;">
              Один из символов города, красивейшее место для прогулок и свадебных фотосессий. 
              Часовня была построена в 2010 году и стала любимым местом горожан.
            </p>
            <div style="margin-top: 16px; color: var(--text-gray); display: flex; align-items: center; gap: 8px;">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
              ул. Московская, сквер
            </div>
          </div>
        </div>

        <div class="event-card" style="display: flex; flex-direction: column;">
          <div class="event-image" style="height: 300px;">
            <img :src="imgAttr2" alt="Парк Заречный">
          </div>
          <div class="event-content" style="flex-grow: 1; display: flex; flex-direction: column;">
            <h3 class="event-title" style="font-size: 24px; margin-bottom: 12px;">Парк Заречный</h3>
            <p class="event-desc" style="flex-grow: 1;">
              Главное место отдыха горожан с ухоженными аллеями, детскими площадками и зонами отдыха. 
              В парке регулярно проводятся городские праздники и фестивали.
            </p>
            <div style="margin-top: 16px; color: var(--text-gray); display: flex; align-items: center; gap: 8px;">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
              ул. Заречная
            </div>
          </div>
        </div>

        <div class="event-card" style="display: flex; flex-direction: column;">
          <div class="event-image" style="height: 300px;">
            <img :src="imgAttr3" alt="Краеведческий музей">
          </div>
          <div class="event-content" style="flex-grow: 1; display: flex; flex-direction: column;">
            <h3 class="event-title" style="font-size: 24px; margin-bottom: 12px;">Краеведческий музей</h3>
            <p class="event-desc" style="flex-grow: 1;">
              Богатая экспозиция, рассказывающая об истории Фролово, быте казаков, природе родного края 
              и подвигах земляков в годы Великой Отечественной войны.
            </p>
            <div style="margin-top: 16px; color: var(--text-gray); display: flex; align-items: center; gap: 8px;">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
              ул. Революционная, 14
            </div>
          </div>
        </div>

        <div class="event-card" style="display: flex; flex-direction: column;">
          <div class="event-image" style="height: 300px;">
            <img :src="imgAttr1" alt="Памятник сталеварам">
          </div>
          <div class="event-content" style="flex-grow: 1; display: flex; flex-direction: column;">
            <h3 class="event-title" style="font-size: 24px; margin-bottom: 12px;">Памятник сталеварам</h3>
            <p class="event-desc" style="flex-grow: 1;">
              Монумент, посвященный труженикам сталелитейной промышленности, которая играет важную роль 
              в экономике нашего города. Установлен на площади перед заводом.
            </p>
            <div style="margin-top: 16px; color: var(--text-gray); display: flex; align-items: center; gap: 8px;">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="18" height="18"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
              ул. Строителей, заводская площадь
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

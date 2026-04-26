<script setup>
import imgHero from '../assets/images/hero.jpg'
import imgAbout from '../assets/images/about.jpg'
import imgEvent1 from '../assets/images/event1.jpg'
import imgEvent2 from '../assets/images/event2.jpg'
import imgEvent3 from '../assets/images/event3.jpg'
import imgAttrMain from '../assets/images/attr_main.jpg'
import imgAttrTop from '../assets/images/attr_top.jpg'
import imgAttrBl from '../assets/images/attr_bl.jpg'
import imgAttrBr from '../assets/images/attr_br.jpg'
import imgNews1 from '../assets/images/news1.jpg'
import imgNews2 from '../assets/images/news2.jpg'
import imgNews3 from '../assets/images/news3.jpg'
</script>

<template>
  <!-- Hero -->
  <section class="hero" style="padding: 0; max-width: 100%;">
    <img :src="imgHero" alt="Фролово" class="hero-bg" />
    <div class="hero-content">
      <h1 class="desktop-only">Администрация</h1>
      <h1 class="mobile-only" style="display:none; font-size: 32px;">Добро пожалуй<br>в Фролово</h1>
      <div class="hero-actions desktop-only">
        <router-link to="/appeals/create" class="btn">Оставить обращение <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M12 5l7 7-7 7"/></svg></router-link>
        <button class="btn-secondary">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>
        </button>
      </div>
      <div class="hero-actions mobile-only flex" style="display:none; justify-content: center;">
        <button class="btn-secondary" style="background: rgba(255,255,255,0.3); width: 64px; height: 64px; border-radius: 50%;">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="5 3 19 12 5 21 5 3"/></svg>
        </button>
      </div>
    </div>
  </section>

  <!-- About -->
  <section class="about">
    <div class="about-text">
      <div class="section-line"></div>
      <h2>Основана в 1868 году:<br>Наследие стойкости</h2>
      <p>Фролово — это больше, чем географическая точка; это центр региональной промышленности и культурного наследия в Волгоградской области. От своих скромных истоков как железнодорожного поселка до современного статуса живого промышленного центра.</p>
      <p>Наша администрация привержена сохранению этой исторической глубины, одновременно интегрируя технологии «умного города», которые обслуживают каждого гражданина с точностью и заботой.</p>
      <router-link to="/about" class="read-more">Прочитать полную историю</router-link>
    </div>
    <div class="about-image">
      <img :src="imgAbout" alt="О городе" />
    </div>
  </section>

  <!-- Events -->
  <section class="events">
    <div class="section-header">
      <h2>Предстоящие события</h2>
      <p>Активная гражданская жизнь и культурные вехи</p>
    </div>
    <div class="events-grid">
      <div class="event-card">
        <img :src="imgEvent1" alt="Событие 1" />
        <div class="event-content">
          <div class="event-date">Окт 14, 2024</div>
          <h3>Во Фролово стартовал этап всероссийской военно-патриотической игры «Зарница 2.0»</h3>
        </div>
      </div>
      <div class="event-card">
        <img :src="imgEvent2" alt="Событие 2" />
        <div class="event-content">
          <div class="event-date">Окт 22, 2024</div>
          <h3>Клуб скандинавской ходьбы открывает сезон на «Тропе здоровья»</h3>
        </div>
      </div>
      <div class="event-card">
        <img :src="imgEvent3" alt="Событие 3" />
        <div class="event-content">
          <div class="event-date">Ноя 02, 2024</div>
          <h3>Общегородской субботник</h3>
        </div>
      </div>
    </div>
  </section>

  <!-- Attractions -->
  <section class="attractions">
    <div class="section-header">
      <h2>Достопримечательности города</h2>
    </div>
    <div class="attr-grid">
      <div class="attr-main">
        <img :src="imgAttrMain" alt="Богоявленский собор" />
        <div class="attr-title">Богоявленский собор</div>
      </div>
      <div class="attr-subgrid">
        <div class="attr-top">
          <img :src="imgAttrTop" alt="Парк Железнодорожный" />
          <div class="attr-title">Парк «Железнодорожный»</div>
        </div>
        <div class="attr-bottom">
          <div class="attr-small">
            <img :src="imgAttrBl" alt="Городской дворец культуры" />
            <div class="attr-title" style="font-size: 14px;">Городской дворец культуры</div>
          </div>
          <div class="attr-small">
            <img :src="imgAttrBr" alt="Памятник воину-освободителю" />
            <div class="attr-title" style="font-size: 14px;">Памятник<br>воину-освободителю</div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- News -->
  <section class="news">
    <div class="section-header">
      <h2>Городские новости</h2>
    </div>
    <div class="news-section">
      <div class="news-list">
        <div class="news-item">
          <img :src="imgNews1" alt="Новость 1" />
          <h3>Новый проект осветительной инфраструктуры завершен в центральном районе</h3>
        </div>
        <div class="news-item">
          <img :src="imgNews2" alt="Новость 2" />
          <h3>Открыта регистрация на внеурочную программу по цифровому искусству</h3>
        </div>
        <div class="news-item">
          <img :src="imgNews3" alt="Новость 3" />
          <h3>Фролово принимает новые инициативы по зеленой энергии для общественных зданий</h3>
        </div>
      </div>
      <div class="news-stats">
        <h3>2024</h3>
        <div class="stat-item">
          <div class="stat-circle">82%</div>
          <div class="stat-text">Уровень занятости</div>
        </div>
        <div class="stat-item">
          <div class="stat-circle c-65">65%</div>
          <div class="stat-text">Цифровые услуги</div>
        </div>
        <div class="stat-item">
          <div class="stat-circle c-94">94%</div>
          <div class="stat-text">Качество<br>инфраструктуры</div>
        </div>
        <button class="btn btn-white">Скачать полный отчет</button>
      </div>
    </div>
  </section>
</template>

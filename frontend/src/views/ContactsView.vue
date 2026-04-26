<template>
  <div class="page-header">
    <div class="container">
      <h1 class="page-title">Контакты</h1>
      <div class="breadcrumb">
        <router-link to="/">Главная</router-link>
        <span class="separator">/</span>
        <span class="current">Контакты</span>
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="grid grid-2" style="gap: 40px; align-items: start;">
        <div>
          <h2 style="font-size: 28px; margin-bottom: 24px; color: var(--text-color);">Администрация городского округа город Фролово</h2>
          
          <div style="margin-bottom: 32px;">
            <div style="display: flex; gap: 16px; margin-bottom: 24px;">
              <div style="color: var(--primary); background: rgba(15,59,108,0.1); width: 48px; height: 48px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex-shrink: 0;">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="24" height="24"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>
              </div>
              <div>
                <h3 style="font-size: 18px; margin-bottom: 8px;">Адрес</h3>
                <p style="color: var(--text-gray); line-height: 1.6;">403540, Волгоградская область,<br>г. Фролово, ул. Революционная, д. 14</p>
              </div>
            </div>

            <div style="display: flex; gap: 16px; margin-bottom: 24px;">
              <div style="color: var(--primary); background: rgba(15,59,108,0.1); width: 48px; height: 48px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex-shrink: 0;">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="24" height="24"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>
              </div>
              <div>
                <h3 style="font-size: 18px; margin-bottom: 8px;">Телефоны</h3>
                <p style="color: var(--text-gray); line-height: 1.6;">
                  Приемная: +7 (84465) 2-34-56<br>
                  Канцелярия: +7 (84465) 2-34-57<br>
                  Факс: +7 (84465) 2-34-58
                </p>
              </div>
            </div>

            <div style="display: flex; gap: 16px; margin-bottom: 24px;">
              <div style="color: var(--primary); background: rgba(15,59,108,0.1); width: 48px; height: 48px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex-shrink: 0;">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="24" height="24"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
              </div>
              <div>
                <h3 style="font-size: 18px; margin-bottom: 8px;">Email</h3>
                <p style="color: var(--text-gray); line-height: 1.6;">
                  <a href="mailto:info@frolovo.ru" style="color: var(--primary); text-decoration: none;">info@frolovo.ru</a>
                </p>
              </div>
            </div>

            <div style="display: flex; gap: 16px;">
              <div style="color: var(--primary); background: rgba(15,59,108,0.1); width: 48px; height: 48px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex-shrink: 0;">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="24" height="24"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>
              </div>
              <div>
                <h3 style="font-size: 18px; margin-bottom: 8px;">Режим работы</h3>
                <p style="color: var(--text-gray); line-height: 1.6;">
                  Пн-Чт: 08:00 – 17:00<br>
                  Пт: 08:00 – 16:00<br>
                  Перерыв: 12:00 – 12:48<br>
                  Сб-Вс: выходные дни
                </p>
              </div>
            </div>
          </div>
        </div>

        <div>
          <!-- Placeholder for map -->
          <div style="background: #e5e5e5; width: 100%; height: 400px; border-radius: 8px; display: flex; align-items: center; justify-content: center; color: var(--text-gray);">
            Карта
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

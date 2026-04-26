<script setup>
import { ref } from 'vue'

const tabs = ['Нормативные акты', 'Решения Думы', 'Постановления', 'Проекты документов']
const activeTab = ref(tabs[0])

const documents = [
  {
    id: 1,
    title: 'Постановление № 123-п от 15.05.2024',
    desc: 'Об утверждении порядка предоставления субсидий малому бизнесу',
    date: '15.05.2024',
    format: 'PDF',
    size: '1.2 MB'
  },
  {
    id: 2,
    title: 'Решение городской Думы № 45/6',
    desc: 'О внесении изменений в бюджет городского округа на 2024 год',
    date: '10.05.2024',
    format: 'DOCX',
    size: '450 KB'
  },
  {
    id: 3,
    title: 'Распоряжение главы администрации',
    desc: 'О подготовке к отопительному сезону 2024-2025 гг.',
    date: '05.05.2024',
    format: 'PDF',
    size: '800 KB'
  },
  {
    id: 4,
    title: 'Проект благоустройства территории',
    desc: 'Концепция развития парковой зоны "Заречный" на 2024-2026 годы',
    date: '28.04.2024',
    format: 'PDF',
    size: '5.6 MB'
  },
  {
    id: 5,
    title: 'Отчет об исполнении бюджета',
    desc: 'Ежеквартальный отчет об исполнении бюджета городского округа за 1 квартал 2024 г.',
    date: '20.04.2024',
    format: 'XLSX',
    size: '2.1 MB'
  }
]
</script>

<template>
  <div class="page-header">
    <div class="container">
      <h1 class="page-title">Документы</h1>
      <div class="breadcrumb">
        <router-link to="/">Главная</router-link>
        <span class="separator">/</span>
        <span class="current">Документы</span>
      </div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="docs-tabs" style="display: flex; gap: 8px; margin-bottom: 32px; border-bottom: 1px solid var(--border-color); overflow-x: auto; padding-bottom: 8px;">
        <button 
          v-for="tab in tabs" 
          :key="tab"
          class="docs-tab"
          :class="{ active: activeTab === tab }"
          @click="activeTab = tab"
          style="padding: 12px 24px; background: none; border: none; font-weight: 500; color: var(--text-gray); cursor: pointer; border-radius: 4px;"
          :style="activeTab === tab ? 'color: var(--primary); background: rgba(15,59,108,0.05);' : ''"
        >
          {{ tab }}
        </button>
      </div>

      <div class="docs-list">
        <div v-for="doc in documents" :key="doc.id" class="doc-row" style="display: flex; align-items: flex-start; gap: 16px; padding: 24px; border: 1px solid var(--border-color); border-radius: 8px; margin-bottom: 16px; transition: all 0.2s;">
          <div class="doc-icon" style="color: var(--primary); background: rgba(15,59,108,0.05); width: 48px; height: 48px; border-radius: 8px; display: flex; align-items: center; justify-content: center; flex-shrink: 0;">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="24" height="24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>
          </div>
          <div class="doc-info" style="flex-grow: 1;">
            <h3 class="doc-title" style="margin-bottom: 4px; font-size: 18px;">
              <a href="#" style="color: var(--text-color); text-decoration: none;">{{ doc.title }}</a>
            </h3>
            <p class="doc-desc" style="color: var(--text-gray); margin-bottom: 12px; font-size: 14px;">{{ doc.desc }}</p>
            <div class="doc-meta" style="display: flex; gap: 16px; font-size: 13px; color: #888;">
              <span style="display: flex; align-items: center; gap: 4px;">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="14" height="14"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
                {{ doc.date }}
              </span>
              <span>{{ doc.format }} • {{ doc.size }}</span>
            </div>
          </div>
          <div class="doc-actions" style="display: flex; gap: 8px;">
            <button class="icon-btn" style="color: var(--primary); background: rgba(15,59,108,0.1); border-radius: 4px;" title="Скачать">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="20" height="20"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
            </button>
          </div>
        </div>
      </div>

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

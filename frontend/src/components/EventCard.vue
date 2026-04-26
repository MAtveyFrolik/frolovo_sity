<script setup>
defineProps({
  image: String,
  date: String,
  title: String,
  description: String,
  time: String,
  location: String,
  category: String
})
</script>
<template>
  <div class="event-card">
    <div class="event-image">
      <img :src="image" :alt="title">
      <div v-if="category" class="event-category">{{ category }}</div>
    </div>
    <div class="event-content">
      <div class="event-date">{{ date }}</div>
      <h3 class="event-title">{{ title }}</h3>
      <p class="event-desc">{{ description }}</p>
      <div class="event-meta">
        <span v-if="time">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="16" height="16"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg> 
          {{ time }}
        </span>
        <span v-if="location">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="16" height="16"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg> 
          {{ location }}
        </span>
      </div>
    </div>
  </div>
</template>

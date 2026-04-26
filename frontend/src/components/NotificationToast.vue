<script setup>
import { useNotificationsStore } from '../stores/notifications'
const store = useNotificationsStore()
</script>

<template>
  <div class="toast-container">
    <div 
      v-for="toast in store.toasts" 
      :key="toast.id" 
      class="toast"
      :class="toast.type"
    >
      {{ toast.message }}
    </div>
  </div>
</template>

<style scoped>
.toast-container {
  position: fixed;
  top: 90px;
  right: 24px;
  z-index: 9999;
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.toast {
  background: #fff;
  border-left: 4px solid var(--primary);
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
  padding: 16px 24px;
  border-radius: 4px;
  font-weight: 500;
  animation: slideIn 0.3s ease;
}
.toast.error {
  border-left-color: #E22B26;
}
.toast.success {
  border-left-color: #4CAF50;
}
@keyframes slideIn {
  from { transform: translateX(100%); opacity: 0; }
  to { transform: translateX(0); opacity: 1; }
}
</style>

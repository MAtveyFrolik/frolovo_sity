import api from './index'

export const categoriesAPI = {
  getAll() {
    return api.get('/categories/')
  },
}

export const notificationsAPI = {
  getAll() {
    return api.get('/notifications/')
  },

  markRead(id) {
    return api.patch(`/notifications/${id}/read/`)
  },

  markAllRead() {
    return api.post('/notifications/read-all/')
  },
}

import api from './index'

export const appealsAPI = {
  getAll(params = {}) {
    return api.get('/appeals/', { params })
  },

  getMy(params = {}) {
    return api.get('/my-appeals/', { params })
  },

  getById(id) {
    return api.get(`/appeals/${id}/`)
  },

  create(formData) {
    return api.post('/appeals/', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
  },

  update(id, data) {
    return api.patch(`/appeals/${id}/`, data)
  },

  delete(id) {
    return api.delete(`/appeals/${id}/`)
  },

  updateStatus(id, data) {
    return api.patch(`/appeals/${id}/status/`, data)
  },

  addResponse(id, data) {
    return api.post(`/appeals/${id}/response/`, data)
  },

  getMessages(id) {
    return api.get(`/appeals/${id}/messages/`)
  },

  sendMessage(id, content) {
    return api.post(`/appeals/${id}/messages/`, { content })
  },

  getAdminStats() {
    return api.get('/admin-stats/')
  },
}

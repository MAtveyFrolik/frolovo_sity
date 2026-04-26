import api from './index'

export const authAPI = {
  login(email, password) {
    return api.post('/token/', { email, password })
  },

  register(data) {
    return api.post('/register/', data)
  },

  refreshToken(refresh) {
    return api.post('/token/refresh/', { refresh })
  },

  getProfile() {
    return api.get('/profile/')
  },

  updateProfile(data) {
    return api.patch('/profile/', data)
  },
}

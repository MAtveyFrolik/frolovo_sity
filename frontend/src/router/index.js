import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const routes = [
  { path: '/', name: 'home', component: () => import('../views/HomeView.vue') },
  { path: '/about', name: 'about', component: () => import('../views/AboutView.vue') },
  { path: '/events', name: 'events', component: () => import('../views/EventsView.vue') },
  { path: '/attractions', name: 'attractions', component: () => import('../views/AttractionsView.vue') },
  { path: '/enterprises', name: 'enterprises', component: () => import('../views/EnterprisesView.vue') },
  { path: '/documents', name: 'documents', component: () => import('../views/DocumentsView.vue') },
  { path: '/news', name: 'news', component: () => import('../views/NewsView.vue') },
  { path: '/contacts', name: 'contacts', component: () => import('../views/ContactsView.vue') },
  { path: '/login', name: 'login', component: () => import('../views/LoginView.vue') },
  { path: '/register', name: 'register', component: () => import('../views/RegisterView.vue') },
  { path: '/appeals/create', name: 'create-appeal', component: () => import('../views/CreateAppealView.vue') },
  {
    path: '/profile',
    name: 'profile',
    component: () => import('../views/ProfileView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/appeals/my',
    name: 'my-appeals',
    component: () => import('../views/MyAppealsView.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/appeals/:id',
    name: 'appeal-detail',
    component: () => import('../views/AppealDetailView.vue'),
    meta: { requiresAuth: true },
    props: true,
  },
  {
    path: '/admin/appeals',
    name: 'admin-appeals',
    component: () => import('../views/AdminAppealsView.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
  },
  {
    path: '/admin/appeals/:id',
    name: 'admin-appeal-detail',
    component: () => import('../views/AppealDetailView.vue'),
    meta: { requiresAuth: true, requiresAdmin: true },
    props: true,
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior() {
    return { top: 0 }
  },
})

router.beforeEach(async (to, from, next) => {
  const authStore = useAuthStore()

  if (authStore.isAuthenticated && !authStore.user) {
    await authStore.init()
  }

  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    return next({ name: 'login', query: { redirect: to.fullPath } })
  }

  if (to.meta.requiresAdmin && !authStore.isAdmin) {
    return next({ name: 'home' })
  }

  next()
})

export default router

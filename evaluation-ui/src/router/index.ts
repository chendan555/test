import { createRouter, createWebHistory } from 'vue-router'
import Evaluation from '../views/Evaluation.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', redirect: '/evaluation' },
    { path: '/evaluation', component: Evaluation }
  ]
})

export default router

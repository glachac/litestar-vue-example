import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import WordView from '../views/WordView.vue'
import TodoView from '../views/TodoView.vue'
import FormView from '../views/FormView.vue'
import StatesView from '../views/StatesView.vue'

const routes = [
  { path: '/', name: 'Home', component: HomeView },
  { path: '/word', name: 'Word', component: WordView },
  { path: '/todo', name: 'Todo', component: TodoView },
  { path: '/form', name: 'Form', component: FormView },
  { path: '/states', name: 'States', component: StatesView },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router

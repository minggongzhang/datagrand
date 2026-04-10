import { createRouter, createWebHistory } from 'vue-router'

// 导入组件
const Home = () => import('../views/Home.vue')
const AIAgent = () => import('../views/products/AIAgent.vue')
const RPA = () => import('../views/products/RPA.vue')
const KMS = () => import('../views/products/KMS.vue')
const LargeModel = () => import('../views/products/LargeModel.vue')
const IDP = () => import('../views/products/IDP.vue')
const OCR = () => import('../views/products/OCR.vue')
const Recommend = () => import('../views/products/Recommend.vue')

// 路由配置
const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home
  },
  {
    path: '/products/agent',
    name: 'AIAgent',
    component: AIAgent
  },
  {
    path: '/products/rpa',
    name: 'RPA',
    component: RPA
  },
  {
    path: '/products/kms',
    name: 'KMS',
    component: KMS
  },
  {
    path: '/products/large-model',
    name: 'LargeModel',
    component: LargeModel
  },
  {
    path: '/products/idp',
    name: 'IDP',
    component: IDP
  },
  {
    path: '/products/ocr',
    name: 'OCR',
    component: OCR
  },
  {
    path: '/products/recommend',
    name: 'Recommend',
    component: Recommend
  }
]

// 创建路由实例
const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
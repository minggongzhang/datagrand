import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [vue()],
  base: './',
  //配置一下路径别名映射
  resolve: {
    alias: {
      '@': '/src',
    },
  },
})
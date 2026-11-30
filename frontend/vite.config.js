import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    port: 5173,
    strictPort: true,
    proxy: {
      // 保留浏览器 Host，使 Django CSRF 同源判断与浏览器一致。
      '/api/': { target: 'http://127.0.0.1:8000', changeOrigin: false },
    },
  },
  test: { environment: 'jsdom' },
})

import { createApp } from 'vue'
import { createPinia } from 'pinia'
import { ElAlert, ElButton, ElConfigProvider, ElForm, ElFormItem, ElInput, ElTag } from 'element-plus'
import 'element-plus/dist/index.css'
import 'element-plus/theme-chalk/dark/css-vars.css'
import './styles/main.css'
import App from './App.vue'
import router from './router'
import { useAppearanceStore } from './stores/appearance'

const app = createApp(App)
const pinia = createPinia()
app.use(pinia)
useAppearanceStore(pinia).apply()
app.use(router)
// 只注册已使用组件，避免初始页面引入整个组件库。
for (const component of [ElAlert, ElButton, ElConfigProvider, ElForm, ElFormItem, ElInput, ElTag]) {
  app.component(component.name, component)
}
app.mount('#app')

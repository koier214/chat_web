import { defineStore } from 'pinia'

// 只登记已实现的皮肤；未来增加节日皮肤时不改变 Theme 维度。
export const skins = Object.freeze({ default: { label: '默认' } })

/** 读取外观偏好；隐私模式或禁用存储时回退至明亮主题。 */
function savedTheme() {
  try {
    return localStorage.getItem('chat_web.theme') === 'dark' ? 'dark' : 'light'
  } catch {
    return 'light'
  }
}

export const useAppearanceStore = defineStore('appearance', {
  state: () => ({ theme: savedTheme(), skin: 'default' }),
  actions: {
    /** 将两个维度分别映射到根节点与组件库暗色标记。 */
    apply() {
      document.documentElement.dataset.theme = this.theme
      document.documentElement.dataset.skin = this.skin
      document.documentElement.classList.toggle('dark', this.theme === 'dark')
    },
    /** 切换明暗；存储不可用不影响当前页面操作。 */
    toggleTheme() {
      this.theme = this.theme === 'dark' ? 'light' : 'dark'
      try { localStorage.setItem('chat_web.theme', this.theme) } catch { /* 仍使用内存状态。 */ }
      this.apply()
    },
  },
})

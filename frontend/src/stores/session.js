import { defineStore } from 'pinia'
import * as auth from '../api/auth'

export const useSessionStore = defineStore('session', {
  state: () => ({ user: null, loaded: false }),
  actions: {
    /** 刷新会话；请求失败时丢弃过期用户信息。 */
    async refresh() {
      try {
        const { data } = await auth.getCurrentUser()
        this.user = data.user
        this.loaded = true
      } catch (error) {
        this.user = null
        this.loaded = false
        throw error
      }
    },
    /** 仅在内存中维护登录信息。 */
    async login(credentials) {
      const { data } = await auth.login(credentials)
      this.user = data.user
      this.loaded = true
    },
    /** 服务端注销成功后清理本地状态。 */
    async logout() {
      await auth.logout()
      this.user = null
      this.loaded = true
    },
  },
})

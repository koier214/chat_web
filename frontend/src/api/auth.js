import { api } from './client'

/** 读取当前会话。 */
export const getCurrentUser = () => api.get('auth/me/')

/** 登录前先建立 CSRF Cookie，登录接口同样受 CSRF 保护。 */
export async function login(credentials) {
  await api.get('auth/csrf/')
  return api.post('auth/login/', credentials)
}

/** 注销当前会话。 */
export async function logout() {
  await api.get('auth/csrf/')
  return api.post('auth/logout/')
}

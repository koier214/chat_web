import axios from 'axios'

// 会话 Cookie 由浏览器管理，令牌每次读取以适应登录后的 CSRF 轮换。
export const api = axios.create({
  baseURL: '/api/v1/',
  timeout: 10000,
  withCredentials: true,
  xsrfCookieName: 'csrftoken',
  xsrfHeaderName: 'X-CSRFToken',
})

/** 提取可展示的接口错误，兼容代理返回的非 JSON 响应。 */
export function errorMessage(error) {
  if (error.response?.status === 403) return '请求被拒绝，请刷新页面后重试。'
  if (error.response?.status >= 500) return '服务暂不可用，请确认后端已启动且数据库已配置。'
  const detail = error.response?.data?.detail
  return typeof detail === 'string' ? detail : '连接失败，请确认后端已启动。'
}

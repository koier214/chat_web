<script setup>
import { onMounted, reactive, ref } from 'vue'
import { useSessionStore } from '../stores/session'
import { errorMessage } from '../api/client'

const session = useSessionStore()
const form = reactive({ username: '', password: '' })
const busy = ref(false)
const message = ref('')

/** 查询现有会话，失败时展示可重试状态。 */
async function refresh() {
  busy.value = true
  try { await session.refresh() } catch (error) { message.value = errorMessage(error) }
  finally { busy.value = false }
}

/** 提交凭据，结束后不保留密码。 */
async function submit() {
  if (!form.username.trim() || !form.password) { message.value = '请填写用户名和密码。'; return }
  busy.value = true
  message.value = ''
  try {
    await session.login({ username: form.username.trim(), password: form.password })
  } catch (error) {
    message.value = errorMessage(error)
  } finally {
    form.password = ''
    busy.value = false
  }
}

/** 注销当前会话并保留失败提示。 */
async function signOut() {
  busy.value = true
  message.value = ''
  try { await session.logout() } catch (error) { message.value = errorMessage(error) }
  finally { busy.value = false }
}
onMounted(refresh)
</script>

<template>
  <section class="surface login-panel">
    <span class="eyebrow">欢迎回来</span>
    <h1>一起收藏日常</h1>
    <p class="muted">使用已有账号登录。当前不提供公开注册。</p>
    <el-alert v-if="message" :title="message" type="error" :closable="false" show-icon />
    <template v-if="session.user">
      <p>已登录：{{ session.user.username }}</p>
      <p>记录管理页面尚未开放。</p>
      <el-button @click="signOut" :loading="busy">退出登录</el-button>
    </template>
    <el-form v-else @submit.prevent="submit" label-position="top" :model="form">
      <el-form-item label="用户名">
        <el-input v-model="form.username" autocomplete="username" maxlength="150" :disabled="busy" />
      </el-form-item>
      <el-form-item label="密码">
        <el-input v-model="form.password" type="password" autocomplete="current-password" maxlength="1024" show-password :disabled="busy" />
      </el-form-item>
      <el-button type="primary" native-type="submit" :loading="busy">登录</el-button>
    </el-form>
  </section>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { api } from '../api/client'

const connection = ref('checking')

/** 单独检测 HTTP 服务，不将存活检查等同于数据库可用。 */
async function checkConnection() {
  connection.value = 'checking'
  try {
    const { data } = await api.get('health/')
    connection.value = data.status === 'ok' ? 'online' : 'offline'
  } catch {
    connection.value = 'offline'
  }
}
onMounted(checkConnection)
</script>

<template>
  <section class="hero">
    <span class="eyebrow">OUR LITTLE STORY</span>
    <h1>让每个平常，<br />都有被记住的地方。</h1>
    <p>文字、照片，还有那些不想忘记的片刻。<br />这里将是我们一起搭建的小小收藏夹。</p>
    <RouterLink to="/login"><el-button type="primary" size="large">进入小笨小窝</el-button></RouterLink>
  </section>
  <section class="content-grid" aria-label="项目当前状态">
    <article class="surface">
      <span class="eyebrow">从这里开始</span>
      <h2>第一篇故事，还在酝酿</h2>
      <p>记录功能尚未开放。等我们确定内容和展示方式，再把回忆慢慢放进来。</p>
      <el-tag type="info" effect="plain">项目基础框架</el-tag>
    </article>
    <aside class="surface connection-panel" aria-live="polite">
      <h2>连接状态</h2>
      <p>{{ connection === 'checking' ? '正在检查后端服务…' : connection === 'online' ? '后端 HTTP 服务已连接' : '后端服务暂未连接' }}</p>
      <p class="muted">此检查不包含数据库。登录需要先配置 MySQL 并执行迁移。</p>
      <el-button @click="checkConnection" :loading="connection === 'checking'">重新检查</el-button>
    </aside>
  </section>
</template>

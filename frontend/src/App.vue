<script setup>
import { useAppearanceStore } from './stores/appearance'
import zhCn from 'element-plus/es/locale/lang/zh-cn'
const appearance = useAppearanceStore()
</script>

<template>
  <el-config-provider :locale="zhCn">
  <div class="site-shell">
    <header class="site-header">
      <RouterLink class="brand" to="/">我们的片刻<span>把平常的日子，好好收藏。</span></RouterLink>
      <nav aria-label="主导航">
        <RouterLink to="/">首页</RouterLink>
        <RouterLink to="/login">登录</RouterLink>
        <el-button @click="appearance.toggleTheme" :aria-label="appearance.theme === 'light' ? '切换深色模式' : '切换浅色模式'">
          {{ appearance.theme === 'light' ? '夜晚' : '白天' }}
        </el-button>
      </nav>
    </header>
    <main><RouterView /></main>
    <footer>我们的片刻 · 一起慢慢完成</footer>
  </div>
  </el-config-provider>
</template>

# 前端

Vue 3 + JavaScript 的页面框架，当前提供首页、登录、404 和明暗切换。

| 文件/目录 | 用途 |
| --- | --- |
| `src/main.js`、`src/App.vue` | 应用初始化、按需注册 Element Plus、公共布局 |
| `src/router/` | 页面路由；未知地址显示 404 |
| `src/views/` | 首页、登录和未找到页面 |
| `src/api/` | Axios 同域请求、CSRF 配置和认证请求 |
| `src/stores/` | Pinia 会话与外观状态；外观测试就近存放 |
| `src/styles/` | 语义变量、明暗 Theme 与 Skin 扩展入口 |
| `vite.config.js` | Vue 插件、开发代理、固定 5173 端口和测试环境 |
| `package.json`、`package-lock.json` | 精确依赖与安装锁；后续安装用 `npm ci` |
| `.npmrc` | 官方 npm 源、项目内缓存，不修改全局配置 |

## 运行与验证

在本目录执行：

```powershell
npm ci
npm run dev
# 另开终端进行验证
npm run build
npm test
```

协作复现优先对齐已验证的 Node.js 26.12.1、npm 11.5.2；Node 24 是 package.json 允许但尚未验证的可选环境。访问 `http://localhost:5173/`，`/api/` 代理到 `127.0.0.1:8000`，不启用任意跨域。后端未运行时首页如实显示未连接；登录完整流程需要数据库迁移和已有账号。

`npm run preview` 仅预览生产产物，不提供 API 代理或生产服务配置；完整联调使用 `npm run dev`，生产使用 Nginx 同域代理。当前未设置 lint 命令。

## 外观与状态

Theme 仅实现 light/dark，默认 light，用户手动选择保存在 localStorage；Skin 当前仅登记 default。节日自动切换、强制皮肤和跨设备同步尚未实现。Session 用户信息仅保存在内存；登录密码不持久化。ECharts 已安装但未加载到页面，待统计需求确定后使用。

组件库只注册已使用的组件；新增组件时同步 `main.js`，不要恢复全库注册。测试 DOM 环境固定为 jsdom 26.1.0；此次更高版本的依赖解析失败，未采用。将来升级时重新验证，不绕过包完整性检查。

共享 `.npmrc` 不指定操作系统专属的命令解释器。若某台 Windows 电脑缺少 `ComSpec`，应修复该电脑自身的环境变量，而不是修改团队配置；排错见 [根目录 README](../README.md#9-常见问题)。首次拉取和环境配置见 [协作者指南](../README.md#5-另一位开发者首次拉取与配置)，确切版本见 [版本表](../README.md#2-软件与版本)。其他约定见 [AGENTS](../AGENTS.md)。

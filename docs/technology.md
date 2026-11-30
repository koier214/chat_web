# 技术选型说明

架构基线：V1.0；编写日期：2026-11-30。面向两人练手的恋爱记录网站，预计同时访问少于 50 人。该规模是规划假设，不是性能测试结论。业务仍在讨论；现已建立前后端框架和依赖锁定文件，维护者本机数据库已配置且现有迁移全部应用。MySQL 选型为 8.0，实际服务端已核对为 8.0.44，维护者确认可登录 Admin。另一位开发者需按 [项目 README](../README.md) 独立配置。

## 1. 已定方案与取舍

| 层次 | 已定选型 | 选择原因 | 替代方案与暂不采用的原因 |
| --- | --- | --- | --- |
| 页面 | Vue 3、原生 HTML/CSS/JavaScript | 组件便于两人分工，同时练习原生基础；原生三件套用于 Vue 模板、样式和逻辑 | React 同样可行，但再学一套生态收益有限；纯原生页面在状态和复用增多后维护较繁琐 |
| 构建 | Vite | 开发服务和生产构建集中管理 | Vue CLI 不作为新项目基线；手工配置 Webpack 增加学习成本 |
| 路由、状态 | Vue Router、Pinia | 路由统一管理；仅共享登录态、外观偏好等跨页面状态 | 不手写路由；不把所有页面数据都放入全局状态；Vuex 不作为 Vue 3 新项目首选 |
| 组件 | Element Plus | 快速完成表单、弹窗和管理界面，页面主题可用变量调整 | 全部自研组件成本较高；其他组件库没有当前明确需求优势 |
| 请求 | Axios | 集中处理 API 地址、CSRF 请求头及错误 | fetch 足够轻量，但需要自行统一部分请求处理；不同时维护两套请求封装 |
| 图表 | ECharts | 支持纪念日或记录统计，按页面需要加载 | 简单数字展示无需图表；不为展示图表额外建设统计平台 |
| 服务端 | Python 3.12、Django 5.2 LTS、DRF | Django 自带 ORM、Auth、Session、CSRF、Admin；DRF 提供序列化和 API 权限基础 | Flask/FastAPI 可以实现，但需自行组合管理后台、认证和数据库工具；本项目更重视快速完成完整业务 |
| 数据库访问 | Django ORM、mysqlclient | 模型、迁移和事务统一管理；mysqlclient 连接 MySQL | 不另引 SQLAlchemy；原生 SQL 仅在有证据的特殊需求下使用 |
| 数据库 | MySQL 8.0、InnoDB、utf8mb4 | 满足用户指定技术栈，支持事务、外键和中文/emoji | SQLite 省配置，但开发与部署统一使用 MySQL 更易发现差异；PostgreSQL 可行，目前无迁移必要 |
| 登录 | Django Auth + 数据库 Session + CSRF | 同域浏览器网站直接使用 Django 能力，便于退出和会话管理 | JWT 暂无跨端需求，还需处理刷新、撤销和令牌存储；不自研密码算法 |
| 媒体 | 本地文件 + 数据库元信息 | 运维简单，通过 Django Storage 接口预留对象存储迁移 | 对象存储后续按容量和带宽引入；数据库不存图片、视频二进制 |
| 部署 | 单 Linux 服务器、Nginx + Gunicorn、同域名 | Nginx 处理 HTTPS、静态资源和反向代理，Gunicorn 运行 Django | 不上微服务、Kubernetes、负载均衡集群；Docker Compose 可选 |
| 协作 | GitHub 单仓库、feature branch + PR | 前后端和接口文档一起审查，降低两人同步成本 | 多仓库会增加接口及版本协调成本 |

前后端分离指代码与职责分离，不要求分域部署。生产浏览器统一从一个域名访问页面与 `/api/`，可避免常规跨域配置。选择单机不代表已验证容量，图片/视频大小和网络带宽仍会影响体验。

## 2. 版本与依赖策略

下表记录版本选择策略；实际安装版本以 `frontend/package.json`、`frontend/package-lock.json` 和 `backend/requirements.txt` 为准。范围说明不能替代锁文件，也不代表已验证生产部署。

| 项目 | 版本线或初始化要求 | 说明 |
| --- | --- | --- |
| Python | 3.12.x | 已定；采用可获得且兼容的安全补丁版本 |
| Django | `>=5.2,<5.3` | 已定 5.2 LTS；初始化时锁定具体补丁 |
| MySQL | 8.0.x | 已定；InnoDB，库/表/连接核对 utf8mb4 |
| Vue / Router / Pinia | Vue 3.x；Router、Pinia 选兼容 Vue 3 的稳定版 | 已定工具；具体版本待初始化验证 |
| Vite / Vue 插件 | Vite 与 `@vitejs/plugin-vue` 配套稳定版 | 不直接把 `latest` 当长期版本约束 |
| Element Plus / Axios / ECharts | Element Plus 2.x；其余选兼容稳定版 | 初始化后记录确切版本；图表按需加载 |
| DRF / mysqlclient | DRF 选支持 Django 5.2 的稳定版；mysqlclient 不低于 2.2.1 | 仍需验证 Python 3.12、系统依赖和安装组合 |
| Node.js / npm | 协作复现优先对齐已验证的 Node.js 26.12.1、npm 11.5.2 | package.json 允许 Node 24，但该环境尚未验证 |
| Gunicorn / Nginx | 部署时选择受维护兼容版本并记录 | Gunicorn 在 Linux 生产运行；Windows 本地使用 Django 开发服务 |
| Pillow | 采用 ImageField 或图片解码校验时加入 | 建议项，不宣称已安装 |
| 测试、格式工具 | Django 测试、Vitest + jsdom 已配置；其他工具暂未引入 | 不提供未配置的 lint 或格式化命令 |

前端提交 `package.json` 和 `package-lock.json`，后续安装使用 `npm ci`。后端已在 `backend/requirements.txt` 锁定实际安装的直接及间接依赖；升级在项目虚拟环境执行，运行相关检查后通过 `pip freeze` 更新清单，不使用全局 Python 环境生成它。MySQL 驱动若需本机编译，先记录编译工具和客户端库要求；不要静默替换驱动。

配置使用环境变量和不含密钥的 `backend/.env.example`。已增加并锁定小型依赖 `python-dotenv`，仅加载 `backend/.env`，让两人的本地配置方式一致；系统环境变量优先。不手写环境文件解析器。Vite 的 `VITE_*` 会进入浏览器产物，只允许公开配置。

### 当前安装与验证边界

本次使用 Python 3.12.10、Node.js 26.12.1、npm 11.5.2；协作者优先对齐该已验证环境，Node 24 仍为未验证的可选环境。Django 5.2.19、DRF 3.18.3、mysqlclient 2.3.2 已安装在项目虚拟环境。前端 Vue 3.5.46、Vite 8.4.0、Element Plus 2.14.9 及其他确切版本见依赖文件。

Vitest 已配置，jsdom 固定为可安装的 26.1.0；首次尝试更高版本时其间接依赖无法解析，因此没有采用。前端构建和外观测试、后端无数据库测试已通过；维护者本机 MySQL 已连接并完成迁移，维护者确认可登录 Admin，完整自动化会话测试尚未执行。Gunicorn/Nginx 仍属于部署阶段工具，当前未安装或锁定。Pillow 未引入，因为本次没有实现图片模型或上传。

前端项目 `.npmrc` 使用官方 npm 源及项目内缓存；本次最初安装受机器原 npm 镜像设置影响，锁文件中保留实际来源和完整性值，后续更新通过安装工具维护，不手动改包校验值。运行入口和本机命令问题见 [项目 README](../README.md)。

## 3. 保持简单的边界

首期不默认引入 Redis、Celery、消息队列、搜索服务、自动视频转码或独立认证服务。先实现记录浏览、管理员维护与所需登录能力；普通用户开户方式、评论流程和统计内容确认后再实现。需要后台任务时先说明实际触发条件、成本和失败处理。

## 4. 官方核对入口

以下用于核对兼容性和安全行为，不代表本仓库已验证这些软件的组合。核对日期：2026-11-30。

- [Django 5.2 发布说明](https://docs.djangoproject.com/en/5.2/releases/5.2/)：LTS 与 Python 版本兼容信息。
- [Django 5.2 数据库说明](https://docs.djangoproject.com/en/5.2/ref/databases/)：MySQL 与驱动要求。
- [Vite 入门](https://vite.dev/guide/)：安装环境要求；初始化时再次核对。
- [MySQL 8.0 参考手册](https://dev.mysql.com/doc/refman/8.0/en/)、[字符集说明](https://dev.mysql.com/doc/refman/8.0/en/charset.html)：版本参考与 utf8mb4。
- [DRF 认证](https://www.django-rest-framework.org/api-guide/authentication/)：SessionAuthentication 与登录 CSRF 的注意点。
- [Django 部署检查](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/)：生产设置和上传文件边界。

架构与待确认项见 [architecture.md](architecture.md)，仓库入口见 [README](../README.md)，开发约定见 [AGENTS](../AGENTS.md)。

# 后端

Django 5.2 LTS + DRF + MySQL 8.0 的基础框架。当前维护者已配置本地数据库，已核对 MySQL 8.0.44 及全部已应用迁移，维护者确认可登录 Admin。另一位开发者仍需独立创建本机环境、数据库和账号，完整步骤见 [项目 README](../README.md#5-另一位开发者首次拉取与配置)。

| 文件/目录 | 用途 |
| --- | --- |
| `manage.py` | 管理命令入口 |
| `config/` | 环境加载、设置、路由和 WSGI；不公开媒体目录 |
| `apps/accounts/` | 最小 AbstractUser、Admin、会话接口及初始迁移 |
| [apps/records/README.md](apps/records/README.md) | 记录领域边界；暂无业务模型与接口 |
| `tests/test_framework.py` | 无数据库的 HTTP、CSRF、输入和媒体路径测试 |
| `tests/test_auth.py` | 真实数据库的 Session、CSRF 轮换与注销测试，尚未执行 |
| `requirements.txt` | 本次实际安装的直接与间接依赖精确锁定 |
| `.env.example` | 可提交的配置示例，不含真实密钥 |
| `.env`、`.venv/` | 当前机器本地配置和虚拟环境，忽略提交 |

## 新环境准备

本机已有虚拟环境和随机开发密钥，勿覆盖；新克隆时执行：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip --cache-dir ..\.cache\pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
# 生成后自行填入 .env 的 DJANGO_SECRET_KEY，不提交或分享生成值
.\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

`python-dotenv` 明确加载本目录 `.env`，系统环境变量优先；不搜索其他目录。模板密钥会被拒绝。只在本地使用 `DJANGO_DEBUG=True`，生产需配置正确域名、HTTPS 与安全 Cookie。Gunicorn 仅用于未来 Linux 部署，当前 Windows 依赖清单未安装或锁定它，Nginx/容器配置也尚未提供。

## MySQL 准备

使用 MySQL 8.0，本机客户端为 8.0.44。下面是 DBA 手动执行的示例，**本次未执行**。按实际连接主机调整账号 host，替换示例口令，不能照搬口令到真实环境。

```sql
CREATE DATABASE chat_web CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
CREATE USER 'chat_web'@'localhost' IDENTIFIED BY '<请替换为独立随机口令>';
GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, ALTER, INDEX, DROP, REFERENCES
  ON chat_web.* TO 'chat_web'@'localhost';
```

确认 MySQL 默认存储引擎为 InnoDB，填写 `.env` 的数据库连接参数。应用连接同样指定 utf8mb4、严格模式和 InnoDB。测试会创建 `test_chat_web` 数据库，应为隔离的开发测试账号单独授予所需权限，不扩大生产账号到其他数据库。本次未尝试使用 root，也未修改现有 MySQL 服务、数据库或授权。

## 启动

数据库就绪后执行：

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

Admin 地址是 `http://127.0.0.1:8000/admin/`。前端通过自己的 localhost 地址和 Vite 代理请求 API，不混用浏览器主机名共享 Cookie。常规 `runserver` 启动会检查迁移，未配置数据库时可能退出。

## 已实现的 HTTP 接口

| 方法与路径 | 行为 |
| --- | --- |
| GET `/api/v1/health/` | 返回 `status: ok, database_checked: false`，仅表示 HTTP 服务存活 |
| GET `/api/v1/auth/csrf/` | 设置 CSRF Cookie |
| GET `/api/v1/auth/me/` | 返回当前 `user` 的 ID/用户名，匿名返回 null |
| POST `/api/v1/auth/login/` | 接受 JSON username/password；显式 CSRF 校验，成功建立 Session |
| POST `/api/v1/auth/logout/` | CSRF 校验后注销，返回 `user: null` |

认证响应均禁止缓存。登录失败统一凭据错误，不暴露账号是否存在；不开放注册。请求密码不写日志。DRF 新接口默认需要登录，公开接口应显式声明；用户的 staff 标记不作为业务管理员授权。CSRF 拒绝由 Django 返回 403，可能是 HTML，前端有错误兜底。

当前未提供登录频率限制或正式部署配置，上线前按 [架构说明](../docs/architecture.md) 补齐并验证。没有添加 `/media/` 静态公开映射，未来媒体需另行实现鉴权。

## 检查

```powershell
# 不连接数据库
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test tests.test_framework
# 数据库账号与专用测试库权限配置后
.\.venv\Scripts\python.exe manage.py test
```

已有 7 项无数据库测试通过记录；当前维护者本机迁移已全部应用，并确认可登录 Admin。本次文档更新通过只读命令核对了 MySQL 服务端版本与迁移状态，没有重新执行迁移、创建账号或运行完整数据库测试；手动进入 Admin 不代表前端登录 API 的全部会话测试已通过。另一位开发者的数据库独立维护，不能因这里记录已迁移而跳过首次配置。

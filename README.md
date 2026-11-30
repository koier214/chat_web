# 恋爱记录网站 · chat_web

两人共同开发的恋爱记录网站，采用 Vue 3 前端、Django 后端和 MySQL 数据库。前后端放在同一个 GitHub 仓库中，开发时分别启动，后续计划在单台 Linux 服务器上同域部署。

本文面向首次上传代码的维护者和第一次拉取项目的协作者。Windows 为已验证开发环境；PowerShell、CMD 均可使用。

## 1. 当前进度

- 已有：首页、登录页、404 页、明暗切换、前端路由、Axios 请求层、Pinia 状态和默认 Skin 扩展入口。
- 已有：Django/DRF 框架、自定义用户、Session/CSRF 登录接口、Django Admin 和初始用户迁移。
- 当前维护者已完成本地数据库配置；已核对 MySQL 服务器为 **8.0.44**，现有迁移全部已应用。维护者已确认可登录管理员后台。
- 尚未实现：记录、评论、图片/视频上传、私密媒体读取、节日皮肤调度和业务统计。ECharts 已安装，暂无统计页面。
- 已有验证记录：前端构建、2 项外观测试、后端系统检查和 7 项无数据库测试通过。完整自动化数据库测试、其他操作系统和 Linux 正式部署尚未验证。

**上述数据库与管理员属于当前维护者的电脑。GitHub 不会同步它们；另一位开发者仍需完成下文的首次配置。**

## 2. 软件与版本

### 必装软件

以下为当前电脑实际使用的版本，供协作者复现环境；不表示它们是各软件的最新版本。

| 软件 | 当前验证版本 | 安装与配置要求 |
| --- | --- | --- |
| Python | **3.12.10，64 位** | 项目采用 3.12 系列；Windows 安装时提供 Python Launcher，确保 `py -3.12` 可用 |
| Node.js | **26.12.1** | 用于运行 Vite 和构建前端，安装后确认 `node` 可用 |
| npm | **11.5.2** | 用于安装前端依赖；先检查 Node 安装所附版本，需要完全对齐时再安装该 npm 版本 |
| MySQL Server | **8.0.44** | 选型为 MySQL 8.0；本地开启服务，默认端口 3306，使用 InnoDB 和 utf8mb4 |
| Git | **2.44.0.windows.1** | 用于提交和拉取；其他较新 Git 版本也可，本文命令使用 `git switch` |

优先与上述 Python、Node、npm 和 MySQL 版本对齐，降低两人排错成本。`frontend/package.json` 当前允许 Node `^24.0.0 || >=26.0.0`；Node 24 是可选环境，但尚未在本项目验证，不作为本文已验证环境。不要在首次拉取时直接升级依赖。

软件下载入口：[Python](https://www.python.org/downloads/)、[Node.js](https://nodejs.org/en/download)、[MySQL](https://dev.mysql.com/downloads/mysql/)、[Git](https://git-scm.com/downloads)。需要指定版本时，到相应官方历史版本页面选择；MySQL Workbench 是可选图形工具，不是必需依赖。

安装后关闭并重新打开终端，执行：

```text
py -3.12 --version
node --version
npm --version
mysql --version
git --version
```

`mysql --version` 只确认客户端版本，服务仍需启动。若找不到 `mysql`，将 MySQL 的 `bin` 目录加入本机 PATH，或使用其实际安装路径；不要把某台电脑的安装路径提交到项目配置。

### 前端依赖

由 `frontend/package.json` 指定直接依赖，`frontend/package-lock.json` 锁定完整依赖树；使用 `npm ci` 安装，无需逐个安装这些包。

| 包 | 锁定的直接依赖版本 | 用途 |
| --- | --- | --- |
| vue | 3.5.46 | 页面组件 |
| vue-router | 5.5.3 | 路由 |
| pinia | 4.1.0 | 共享状态 |
| element-plus | 2.14.9 | 通用组件 |
| axios | 1.21.1 | API 请求 |
| echarts | 6.1.0 | 后续图表 |
| vite | 8.4.0 | 开发服务与构建 |
| @vitejs/plugin-vue | 6.0.11 | Vue 编译支持 |
| vitest | 5.1.2 | 前端测试 |
| jsdom | 26.1.0 | 测试 DOM 环境 |

### 后端依赖

由 `backend/requirements.txt` 锁定，安装在项目自己的 `.venv` 中，不依赖全局 Python 包。

| 包 | 锁定版本 | 用途 |
| --- | --- | --- |
| Django | 5.2.19（5.2 LTS） | Web 框架、ORM、认证、管理后台 |
| djangorestframework | 3.18.3 | API 基础 |
| mysqlclient | 2.3.2 | MySQL 驱动 |
| python-dotenv | 1.2.4 | 加载本地 `.env` |
| asgiref | 3.13.0 | 框架依赖 |
| sqlparse | 0.6.1 | 框架依赖 |
| tzdata | 2026.6 | 时区数据 |

后续升级以实际依赖文件为准，并同步本文版本表。Nginx、Gunicorn 属于未来 Linux 部署工具，当前本地开发不需要安装，也没有完成生产配置。

## 3. 目录与文档

```text
chat_web/
  README.md                  首次配置、启动与 GitHub 协作入口
  AGENTS.md                  开发者与 AI 代理规范
  .gitignore                 排除本地配置、依赖和数据
  .editorconfig              文本格式约定
  frontend/
    src/                     Vue 页面、路由、请求与状态
    package.json             前端脚本及直接依赖
    package-lock.json        完整依赖锁定
    vite.config.js           前端端口、代理与测试环境
    .npmrc                   npm 源及项目内缓存
  backend/
    manage.py                Django 管理入口
    config/                  Django 设置、URL 和 WSGI
    apps/accounts/           用户模型、Admin 和登录接口
    apps/records/            记录 app，业务待实现
    tests/                   基础与数据库会话测试
    requirements.txt         后端依赖锁定
    .env.example             可提交的配置模板
  docs/                      技术选型和架构说明
```

本地生成的 `.venv/`、`node_modules/`、`.env`、构建产物和缓存不上传。未来媒体数据位于项目 `data/media/`，日志位于 `logs/`，均已设为忽略提交，不提前创建空目录。

| 文档 | 用途 |
| --- | --- |
| [开发约定](AGENTS.md) | 目录、代码、测试、安全和协作规则 |
| [文档导航](docs/README.md) | 设计资料入口 |
| [技术选型](docs/technology.md) | 为什么选择这些技术及替代方案 |
| [架构设计](docs/architecture.md) | 权限、媒体、API 草案、外观扩展和待确认需求 |
| [前端说明](frontend/README.md) | 前端内部入口及脚本 |
| [后端说明](backend/README.md) | 已实现接口及后端细节 |

## 4. 首次上传到 GitHub（维护者操作）

项目本地根目录为 `D:\koier\chat_web`，Git 主分支为 `main`。远程仓库为 [koier214/chat_web](https://github.com/koier214/chat_web)，克隆地址为 `https://github.com/koier214/chat_web.git`。本节保留首次发布流程；已经拉取到源码的协作者直接按第 5 节配置。

1. GitHub 仓库已由维护者创建。首次发布应使用空仓库，避免额外生成 README、许可证或 `.gitignore` 与本地内容产生首次合并冲突。私有仓库需由仓库所有者邀请协作者，对方接受后才能拉取。
2. 在项目根目录操作。下列 `D:\koier\chat_web` 是当前维护者的目录；若目录不同请自行替换。

```powershell
cd D:\koier\chat_web
git status
git remote -v
git check-ignore backend/.env backend/.venv frontend/node_modules
```

最后一条应列出这三个被忽略的本地路径；它不检查历史提交。提交时应包含源码、迁移文件、文档、两端依赖清单、锁文件和 `.env.example`，不包含 `.env`、数据库备份、真实媒体或账号凭据。

3. 首次使用 Git 时，先配置本仓库的提交身份，将示例姓名和邮箱换为自己的值：

```text
git config user.name "你的提交姓名"
git config user.email "你的GitHub邮箱或隐私邮箱"
```

4. 暂存并检查，确认没有敏感文件后再提交：

```text
git add .
git diff --cached --name-only
git diff --cached
```

检查完成后执行：

```text
git commit -m "Initialize frontend and backend framework"
```

5. 仅在 `git remote -v` 没有 origin 时使用 `remote add`；已有正确地址则跳过添加，直接推送：

```text
git remote add origin https://github.com/koier214/chat_web.git
git push -u origin main
```

按 GitHub 的提示完成身份验证，可用 Git Credential Manager 或已配置的 SSH，不把令牌嵌入仓库 URL。后续正常更新通过功能分支和 PR 合并。

## 5. 另一位开发者首次拉取与配置

### 5.1 拉取项目

先安装第 2 节的软件。打开终端，进入你自己选定的开发目录；仓库可放在任意位置，不要求另一人也使用 `D:\koier`。

执行以下命令拉取本项目：

```text
git clone https://github.com/koier214/chat_web.git chat_web
cd chat_web
```

私有仓库先确认已接受邀请并登录自己的 GitHub 账号。下文的相对路径均以刚拉取的仓库为起点。先阅读 [AGENTS.md](AGENTS.md)。

### 5.2 创建本机 MySQL 数据库和账号

**数据库先创建，Django 的 migrate 后执行。** 每位开发者使用自己的本地 MySQL、项目账号和密码，不需要复制维护者的数据库或 `.env`。

Windows 可按 `Win+R`，输入 `services.msc`，找到安装时创建的 MySQL 服务（例如 `MySQL80`），确认状态为“正在运行”，必要时启动。安装时端口建议保留 3306；若本机已改端口，后面的 `.env` 同步填写实际值。确认服务运行后，在 PowerShell 或 CMD 中登录：

```text
mysql -u root -p
```

输入的是这台电脑 MySQL 的 root 密码，输入时不显示字符。进入 `mysql>` 后，逐行执行下面 SQL；把口令占位文字替换为自己设置的独立密码，保留单引号：

```sql
CREATE DATABASE chat_web CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
CREATE USER 'chat_web'@'localhost' IDENTIFIED BY '替换为本机项目账号的独立强密码';
GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, ALTER, INDEX, DROP, REFERENCES ON chat_web.* TO 'chat_web'@'localhost';
SHOW DATABASES LIKE 'chat_web';
SHOW GRANTS FOR 'chat_web'@'localhost';
EXIT;
```

每条 SQL 都保留空格和末尾分号，避免复制时拼成 `chat_webCHARACTER`。如果数据库或账号已存在，先核对现有用途与权限，不删除重建。此授权只作用于 `chat_web`；应用不要使用 root 连接。

MySQL 应使用 InnoDB 作为默认存储引擎；项目连接也会设置会话引擎、utf8mb4 和严格模式。上述账号用于本机连接，远程数据库的授权 host、网络与凭据应另行确认。

### 5.3 创建 Python 虚拟环境并安装依赖

退出 MySQL 后，回到项目根目录，在 PowerShell 或 CMD 中执行：

```text
cd backend
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip --cache-dir ..\.cache\pip install -r requirements.txt
```

**始终留在 `backend` 目录，不要进入 `.venv\Scripts`。** `manage.py` 在 `backend` 中；命令前面的 `.\.venv\Scripts\python.exe` 已指定使用项目的 Python，无需手动激活虚拟环境。

若没有 `py`，可以用本机 Python 3.12 的实际路径执行 `-m venv .venv`，但先确认版本。不要复制另一人的 `.venv`，也不要用默认 Python 3.13/3.14 代替项目环境。

### 5.4 创建本地配置文件

仍在 `backend` 中。**仅首次、且 `.env` 不存在时复制模板**，已有配置不要覆盖。

PowerShell：

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

CMD：

```cmd
if not exist .env copy .env.example .env
```

打开刚生成的 `.env`。生成自己的 Django 密钥：

```text
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(64))"
```

将输出复制到 `DJANGO_SECRET_KEY`。这是给自己配置的密钥，不要分享。完成后的配置结构如下，所有占位文字都需替换；MySQL 密码必须与刚创建的项目账号一致：

```dotenv
DJANGO_DEBUG=True
DJANGO_SECRET_KEY=替换为刚生成的随机密钥
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
DJANGO_CSRF_TRUSTED_ORIGINS=
DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=chat_web
DB_USER=chat_web
DB_PASSWORD="替换为本机项目账号的密码"
```

此模板只供本地开发。密码包含引号或反斜杠时，按 dotenv 格式正确转义。配置仅从 `backend/.env` 加载，已存在的系统环境变量优先。

`.env` 是配置文件，`.venv` 是 Python 环境目录，两者不同。不要把密码写到 `.venv` 里，也不要修改模板文件填入真实凭据。前端不需要数据库密码，当前也不需要额外的前端 `.env`。

### 5.5 创建数据表、管理员并启动后端

仍在 `backend` 中，依次执行；上一条成功后再执行下一条：

```text
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

| 命令 | 含义 |
| --- | --- |
| `migrate` | 将仓库中的数据库迁移应用到本机数据库，创建用户、会话等表；不会替你创建 MySQL 数据库 |
| `createsuperuser` | 按提示创建本机网站管理员；与 MySQL 项目账号和 root 账号无关 |
| `runserver` | 启动本地 Django 开发服务，保持终端打开 |

迁移文件随源码提交，另一人首次拉取后直接 `migrate`，不需要先 `makemigrations`。密码输入不显示字符是正常现象。另一人的数据库初始为空，不会自动拥有维护者的用户和业务资料。

### 5.6 安装前端依赖并启动

后端保持运行，**另开终端**进入同一仓库的 `frontend` 目录：

```text
npm ci
npm run dev
```

`npm ci` 按锁文件安装依赖；成功后执行 `npm run dev`。当前固定使用 5173 端口，占用时会报错。项目使用 npm 默认命令解释器，没有写死某台电脑的 Windows 路径。

### 5.7 打开页面

| 地址 | 用途 |
| --- | --- |
| [http://localhost:5173/](http://localhost:5173/) | 前端首页 |
| [http://localhost:5173/login](http://localhost:5173/login) | 前端登录页，使用本机创建的网站账号 |
| [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) | Django 管理后台 |
| [http://127.0.0.1:8000/api/v1/health/](http://127.0.0.1:8000/api/v1/health/) | HTTP 存活检查，不检查数据库 |

Vite 会把前端 `/api/` 请求代理到 `127.0.0.1:8000`，不用给前端硬编码后端地址或放开任意跨域。登录时通过对应页面正常建立会话；不要假设不同主机名之间共享 Cookie。

## 6. 以后每次开发如何启动

安装依赖、创建数据库、生成 `.env` 和创建管理员都是首次配置步骤，无需每天重复。

终端一，进入 `backend` 后：

```text
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

终端二，进入 `frontend` 后：

```text
npm run dev
```

两边分别按 `Ctrl+C` 停止。MySQL 服务也必须处于运行状态。若用 CMD 从其他盘符切换到当前维护者目录，可使用 `cd /d D:\koier\chat_web\backend`；PowerShell 用 `cd D:\koier\chat_web\backend`。其他电脑替换为自己的目录。

## 7. 拉取更新与双人协作

从干净的 `main` 分支拉取，再建立功能分支；若工作区已有修改，先妥善提交或暂存，不使用强制覆盖命令丢弃它们。

```text
git switch main
git pull --ff-only
git switch -c feature/your-feature
```

`feature/your-feature` 换成这次功能的简短名称。开发完成后：

```text
git add .
git diff --cached --name-only
git commit -m "Describe the change"
git push -u origin feature/your-feature
```

在 GitHub 创建 PR，由另一人审查后合入 `main`。接口、数据库模型和公共外观规则先沟通再修改；迁移冲突合并前解决，不删除已经共享或应用的迁移。

| 拉取后发生的变化 | 需要做什么 |
| --- | --- |
| 前端锁文件更新 | 在 `frontend` 执行 `npm ci` |
| 后端依赖更新 | 在 `backend` 使用项目 Python 重新安装 `requirements.txt` |
| 新增数据库迁移 | 在 `backend` 执行 `manage.py migrate` |
| `.env.example` 新增字段 | 手动补入自己的 `.env`，不覆盖原密钥或密码 |
| 仅页面或文档变化 | 按实际影响重启服务，无需重建数据库或管理员 |

只有修改模型的一方需要执行 `makemigrations` 生成并提交迁移，另一人拉取后应用。依赖变更同时提交对应清单和锁文件，不提交依赖目录。

## 8. 检查与测试

在 `frontend` 中：

```text
npm run build
npm test
```

在 `backend` 中，不需要创建测试数据库的检查：

```text
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test tests.test_framework
```

数据库已配置且准备好隔离的测试库权限后，完整测试命令是：

```text
.\.venv\Scripts\python.exe manage.py test
```

完整测试会创建并删除 `test_chat_web`，普通开发账号只获授权 `chat_web.*` 时还不能执行。需要本机管理员为隔离的开发测试账号配置测试库权限；不要给生产账号扩大数据库权限。本文更新没有运行完整数据库测试，不把手动登录 Admin 当作全部 API 测试通过。当前未配置 lint 或 CI 脚本。

## 9. 常见问题

| 现象 | 检查方法 |
| --- | --- |
| 找不到 `manage.py` | 当前目录应为 `backend`，不是 `.venv\Scripts` |
| MySQL 报 `Unknown database` | 先执行创建数据库 SQL，`migrate` 只建表不建库 |
| MySQL 报 `Access denied` | 检查项目账号、密码、授权 host 和 `.env`，不要把 root 密码填给项目账号 |
| 无法连接 3306 | 确认 MySQL 服务、端口与 `DB_HOST`；不要重建数据库试错 |
| `DJANGO_SECRET_KEY` 配置错误 | 复制模板后生成自己的随机密钥，不能保留模板值 |
| `mysqlclient` 安装失败 | 核对 64 位 Python 3.12；若目标系统需编译，按驱动官方要求补齐编译器和 MySQL 客户端开发库，不静默替换驱动 |
| npm 打印脚本后直接退出 | Windows 可检查 `ComSpec` 是否指向存在的 `cmd.exe`；只修复该电脑的环境变量，重启终端及启动它的应用，不改共享 `.npmrc` 指定 Windows 解释器 |
| 前端显示后端未连接 | 检查后端终端及 8000 端口；首页仍可单独打开 |
| 端口被占用 | 先检查是否重复启动了本项目；不随意结束其他程序 |

## 10. 部署边界与参考

本说明验证范围是本地 Windows 开发。macOS/Linux 上的虚拟环境 Python 路径通常为 `.venv/bin/python`，MySQL 驱动可能需要系统编译依赖；本文未验证完整跨系统安装。前端保留跨平台默认脚本，仓库没有把 Windows 解释器写进共享配置。

正式部署计划采用单 Linux 服务器、Nginx + Gunicorn 和同域名，Docker Compose 可选。目前没有生产部署配置，`runserver` 和 `vite preview` 都不是正式线上服务；`vite preview` 也不提供当前开发服务器的 API 代理。上线前按 [架构设计](docs/architecture.md) 完成权限、媒体访问、HTTPS、备份与恢复等检查。

安装与协作参考：[Django Windows 安装](https://docs.djangoproject.com/en/5.2/howto/windows/)、[npm ci](https://docs.npmjs.com/cli/v11/commands/npm-ci/)、[上传本地代码到 GitHub](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)。本项目版本以第 2 节和仓库锁文件为准，不直接跟随参考文档中的其他版本示例。

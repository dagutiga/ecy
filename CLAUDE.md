# 二次元联名活动查询平台 (ECY)

## 项目概述

面向二次元爱好者的高校联名活动信息聚合平台，支持品牌 x 动漫 IP 联名活动的搜索、浏览和管理。数据来源包括官网、小红书、微信公众号等。

## 技术栈

- **前端**: Vue 3 + Element Plus + Pinia + Vite
- **后端**: FastAPI + Python 3.10
- **数据库**: MySQL
- **部署**: Nginx

## 项目结构

```
ecy/
├── backend/
│   ├── app.py              # FastAPI 主应用，所有 API 路由在此
│   ├── scrapers/           # 数据采集器
│   │   └── __init__.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── views/
│   │   │   ├── LoginView.vue        # 登录页
│   │   │   ├── RegisterView.vue     # 注册页
│   │   │   ├── HomeView.vue         # 主页（活动列表）
│   │   │   └── ActivityDetailView.vue  # 活动详情页
│   │   ├── router/index.js          # Vue Router 配置
│   │   ├── store/user.js            # Pinia 用户状态
│   │   ├── api/index.js             # API 调用封装
│   │   └── main.js                  # 前端入口
│   ├── dist/                        # 编译后的静态文件（Nginx 部署用）
│   ├── package.json
│   ├── vite.config.js
│   └── index.html
├── nginx.conf               # Nginx 配置
├── README.md
└── CLAUDE.md               # 本文件
```

## 核心功能

| 模块 | API 路由前缀 | 说明 |
|------|-------------|------|
| 用户认证 | `/api/user` | 注册、登录、获取当前用户信息 |
| 活动管理 | `/api/activities` | 活动列表、详情、创建 |

## 数据库表

- `ecy_users` - 用户表 (bcrypt 加密密码)
- `collab_activities` - 联名活动表（brand, ip, title, description, source 等）

## 关键实现细节

### 密码安全
- 用户密码: bcrypt 加密存储 (passlib)
- JWT Token 认证 (python-jose)

### 用户认证流程
1. 注册: POST `/api/user/register` → 存储 bcrypt 加密密码
2. 登录: POST `/api/user/login` → 返回 JWT Token
3. 后续请求: Header 携带 `Authorization: Bearer <token>`

## 运行方式

```bash
# 后端
cd backend
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 8000

# 前端（开发）
cd frontend
npm install
npm run dev

# 前端（生产构建）
npm run build
# 静态文件输出到 dist/ 目录
```

## Nginx 部署

```bash
# 1. 构建前端
cd frontend && npm run build

# 2. 配置 Nginx
cp nginx.conf /etc/nginx/sites-available/ecy
ln -s /etc/nginx/sites-available/ecy /etc/nginx/sites-enabled/

# 3. 重载 Nginx
nginx -s reload
```

## 环境变量

后端使用以下环境变量（或使用默认值）:
- `DB_HOST` - MySQL 主机 (默认: localhost)
- `DB_PORT` - MySQL 端口 (默认: 3306)
- `DB_USER` - MySQL 用户 (默认: root)
- `DB_PASSWORD` - MySQL 密码
- `DB_NAME` - 数据库名 (默认: vm_management)
- `SECRET_KEY` - JWT 密钥 (默认: your-secret-key-change-in-production)

## 待扩展功能

- [ ] 小红书数据采集（需 Cookie/Token）
- [ ] 微信公众号数据采集（需微信开放平台账号）
- [ ] 活动提醒功能
- [ ] 用户收藏功能

## 测试账号

| 用户名 | 密码 | 用途 |
|--------|------|------|
| albus | albus | 测试账号 |

```
## 个人习惯
1. 全部用中文回复
2. 每次回复，结尾加个"喵~"
3. 根据需求文档的功能，拆分成多个小功能
4. 修改或者新增小功能时，都推送到远程仓库，再进行下一个小功能的修改或新增加

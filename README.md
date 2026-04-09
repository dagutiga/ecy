# 二次元联名活动查询平台

二次元联名活动信息查询与管理平台。

## 技术栈

**Backend**: FastAPI + MySQL + JWT认证
**Frontend**: Vue 3 + Vite + Element Plus + Pinia
**Web Server**: Nginx

## 快速开始

### 1. 环境要求

- Python 3.10+
- Node.js 18+
- MySQL 8.0+
- Nginx

### 2. 后端设置

```bash
cd backend

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: .\venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 填入数据库配置

# 启动服务
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### 3. 前端设置

```bash
cd frontend

# 安装依赖
npm install

# 开发模式
npm run dev

# 生产构建
npm run build
```

### 4. Nginx 配置

```bash
# 复制配置到 Nginx
sudo cp nginx.conf /etc/nginx/sites-available/ecy
sudo ln -s /etc/nginx/sites-available/ecy /etc/nginx/sites-enabled/

# 测试并重启
sudo nginx -t
sudo systemctl restart nginx
```

## API 文档

启动后端后访问: http://localhost:8000/docs

### 主要接口

| 方法 | 路径 | 描述 |
|------|------|------|
| POST | /api/user/register | 用户注册 |
| POST | /api/user/login | 用户登录 |
| GET | /api/user/me | 获取当前用户 |
| GET | /api/activities | 获取活动列表 |
| POST | /api/activities | 创建活动(需登录) |
| GET | /api/activities/{id} | 获取活动详情 |

## 目录结构

```
.
├── backend/              # FastAPI 后端
│   ├── app.py           # 主应用
│   ├── scrapers/        # 数据爬虫
│   └── requirements.txt
├── frontend/            # Vue 3 前端
│   ├── src/
│   │   ├── api/        # API 调用
│   │   ├── views/      # 页面组件
│   │   ├── store/      # Pinia 状态
│   │   └── router/     # 路由配置
│   └── package.json
├── nginx.conf          # Nginx 配置
└── README.md
```

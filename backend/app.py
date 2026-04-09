"""
二次元联名活动查询平台 - FastAPI 后端
"""
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel, EmailStr
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
import mysql.connector
from mysql.connector import Error
import os
from typing import Optional, List

# ============== 配置 ==============
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7天

# 数据库配置（使用云运维平台同库）
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "vm_management"),
}

# ============== 密码加密 ==============
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/user/login")

# ============== 数据模型 ==============
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    created_at: Optional[datetime] = None

class Token(BaseModel):
    access_token: str
    token_type: str

class CollabActivity(BaseModel):
    id: int
    brand: str
    ip: str
    title: str
    description: str
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    source: str
    image_url: Optional[str] = None
    url: Optional[str] = None

class CollabActivityCreate(BaseModel):
    brand: str
    ip: str
    title: str
    description: str
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    source: str
    image_url: Optional[str] = None
    url: Optional[str] = None

# ============== 数据库工具 ==============
def get_db_connection():
    """获取数据库连接"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print(f"数据库连接失败: {e}")
        return None

def init_db():
    """初始化数据库表"""
    conn = get_db_connection()
    if not conn:
        return False
    try:
        cursor = conn.cursor()

        # 创建用户表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ecy_users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                password_hash VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 创建联名活动表
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS collab_activities (
                id INT AUTO_INCREMENT PRIMARY KEY,
                brand VARCHAR(100) NOT NULL,
                ip VARCHAR(100) NOT NULL,
                title VARCHAR(255) NOT NULL,
                description TEXT,
                start_date VARCHAR(50),
                end_date VARCHAR(50),
                source VARCHAR(50),
                image_url VARCHAR(500),
                url VARCHAR(500),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                INDEX idx_brand (brand),
                INDEX idx_ip (ip)
            )
        """)

        conn.commit()
        print("数据库初始化成功")
        return True
    except Error as e:
        print(f"数据库初始化失败: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

# ============== 认证工具 ==============
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

async def get_current_user(token: str = Depends(oauth2_scheme)) -> UserResponse:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="无效的认证凭据",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    conn = get_db_connection()
    if not conn:
        raise credentials_exception
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, username, email, created_at FROM ecy_users WHERE username = %s", (username,))
        user = cursor.fetchone()
        if user is None:
            raise credentials_exception
        return UserResponse(**user)
    finally:
        cursor.close()
        conn.close()

# ============== FastAPI 应用 ==============
app = FastAPI(title="二次元联名活动查询平台", version="1.0.0")

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============== 用户认证 API ==============
@app.on_event("startup")
async def startup_event():
    init_db()

@app.post("/api/user/register", response_model=UserResponse)
async def register(user: UserCreate):
    """用户注册"""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="数据库连接失败")

    try:
        cursor = conn.cursor(dictionary=True)

        # 检查用户名是否存在
        cursor.execute("SELECT id FROM ecy_users WHERE username = %s", (user.username,))
        if cursor.fetchone():
            raise HTTPException(status_code=400, detail="用户名已存在")

        # 检查邮箱是否存在
        cursor.execute("SELECT id FROM ecy_users WHERE email = %s", (user.email,))
        if cursor.fetchone():
            raise HTTPException(status_code=400, detail="邮箱已被注册")

        # 创建用户
        password_hash = get_password_hash(user.password)
        cursor.execute(
            "INSERT INTO ecy_users (username, email, password_hash) VALUES (%s, %s, %s)",
            (user.username, user.email, password_hash)
        )
        conn.commit()

        cursor.execute("SELECT id, username, email, created_at FROM ecy_users WHERE username = %s", (user.username,))
        new_user = cursor.fetchone()
        return UserResponse(**new_user)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cursor.close()
        conn.close()

@app.post("/api/user/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """用户登录"""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="数据库连接失败")

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM ecy_users WHERE username = %s", (form_data.username,))
        user = cursor.fetchone()

        if not user or not verify_password(form_data.password, user["password_hash"]):
            raise HTTPException(status_code=401, detail="用户名或密码错误")

        access_token = create_access_token(data={"sub": user["username"]})
        return {"access_token": access_token, "token_type": "bearer"}
    finally:
        cursor.close()
        conn.close()

@app.get("/api/user/me", response_model=UserResponse)
async def get_me(current_user: UserResponse = Depends(get_current_user)):
    """获取当前用户信息"""
    return current_user

# ============== 联名活动 API ==============
@app.get("/api/activities", response_model=List[CollabActivity])
async def get_activities(
    brand: Optional[str] = None,
    ip: Optional[str] = None,
    keyword: Optional[str] = None,
    skip: int = 0,
    limit: int = 20
):
    """获取联名活动列表"""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="数据库连接失败")

    try:
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM collab_activities WHERE 1=1"
        params = []

        if brand:
            query += " AND brand LIKE %s"
            params.append(f"%{brand}%")
        if ip:
            query += " AND ip LIKE %s"
            params.append(f"%{ip}%")
        if keyword:
            query += " AND (title LIKE %s OR description LIKE %s)"
            params.extend([f"%{keyword}%", f"%{keyword}%"])

        query += " ORDER BY created_at DESC LIMIT %s OFFSET %s"
        params.extend([limit, skip])

        cursor.execute(query, params)
        activities = cursor.fetchall()
        return activities
    finally:
        cursor.close()
        conn.close()

@app.post("/api/activities", response_model=CollabActivity)
async def create_activity(activity: CollabActivityCreate, current_user: UserResponse = Depends(get_current_user)):
    """创建联名活动（需登录）"""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="数据库连接失败")

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            """INSERT INTO collab_activities
               (brand, ip, title, description, start_date, end_date, source, image_url, url)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)""",
            (activity.brand, activity.ip, activity.title, activity.description,
             activity.start_date, activity.end_date, activity.source,
             activity.image_url, activity.url)
        )
        conn.commit()

        cursor.execute("SELECT * FROM collab_activities WHERE id = LAST_INSERT_ID()")
        new_activity = cursor.fetchone()
        return new_activity
    finally:
        cursor.close()
        conn.close()

@app.get("/api/activities/{activity_id}", response_model=CollabActivity)
async def get_activity(activity_id: int):
    """获取活动详情"""
    conn = get_db_connection()
    if not conn:
        raise HTTPException(status_code=500, detail="数据库连接失败")

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM collab_activities WHERE id = %s", (activity_id,))
        activity = cursor.fetchone()
        if not activity:
            raise HTTPException(status_code=404, detail="活动不存在")
        return activity
    finally:
        cursor.close()
        conn.close()

@app.get("/")
async def root():
    return {"message": "二次元联名活动查询平台 API", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

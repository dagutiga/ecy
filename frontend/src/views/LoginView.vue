<template>
  <div class="login-container">
    <!-- Floating decorations -->
    <div class="decoration decoration-1"></div>
    <div class="decoration decoration-2"></div>
    <div class="decoration decoration-3"></div>
    <div class="decoration decoration-4"></div>

    <div class="login-card">
      <!-- Logo/Header -->
      <div class="login-header">
        <div class="logo-area">
          <svg class="logo-icon" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="32" cy="32" r="30" fill="#FFE4EC"/>
            <path d="M32 16C24 16 20 24 20 32C20 40 24 48 32 48C40 48 44 40 44 32C44 24 40 16 32 16Z" fill="#FF6B9D"/>
            <circle cx="26" cy="28" r="3" fill="#831843"/>
            <circle cx="38" cy="28" r="3" fill="#831843"/>
            <path d="M28 36C28 36 30 38 32 38C34 38 36 36 36 36" stroke="#831843" stroke-width="2" stroke-linecap="round"/>
            <ellipse cx="22" cy="32" rx="4" ry="3" fill="#FFD700" opacity="0.6"/>
            <ellipse cx="42" cy="32" rx="4" ry="3" fill="#FFD700" opacity="0.6"/>
          </svg>
          <h1>二次元联名活动</h1>
        </div>
        <p class="subtitle">品牌 x 动漫 IP 联名信息</p>
      </div>

      <!-- Form -->
      <el-form ref="formRef" :model="form" :rules="rules" class="login-form">
        <el-form-item prop="username">
          <div class="input-wrapper">
            <el-input
              v-model="form.username"
              placeholder="用户名"
              size="large"
              :prefix-icon="User"
              class="cute-input"
            />
          </div>
        </el-form-item>

        <el-form-item prop="password">
          <div class="input-wrapper">
            <el-input
              v-model="form.password"
              type="password"
              placeholder="密码"
              size="large"
              :prefix-icon="Lock"
              show-password
              class="cute-input"
              @keyup.enter="handleLogin"
            />
          </div>
        </el-form-item>

        <el-form-item>
          <el-button
            type="primary"
            size="large"
            :loading="loading"
            class="login-btn"
            @click="handleLogin"
          >
            登录
          </el-button>
        </el-form-item>
      </el-form>

      <!-- Footer -->
      <div class="login-footer">
        <span>还没有账号？</span>
        <router-link to="/register" class="register-link">立即注册</router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { User, Lock } from '@element-plus/icons-vue'
import { useUserStore } from '../store/user'

const router = useRouter()
const userStore = useUserStore()
const formRef = ref()
const loading = ref(false)

const form = reactive({
  username: '',
  password: ''
})

const rules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }]
}

async function handleLogin() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  loading.value = true
  try {
    await userStore.login(form.username, form.password)
    ElMessage.success('登录成功')
    router.push('/')
  } catch (error) {
    ElMessage.error(error.response?.data?.detail || '登录失败')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
/* CSS Variables for Sanrio Theme */
:root {
  --primary: #FF6B9D;
  --secondary: #FFE4EC;
  --accent: #FFD700;
  --background: #FFF5F8;
  --text: #831843;
  --text-light: #BE185D;
}

.login-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #FFF5F8 0%, #FFE4EC 50%, #FFF0F5 100%);
  padding: 20px;
  position: relative;
  overflow: hidden;
}

/* Floating Decorations */
.decoration {
  position: absolute;
  border-radius: 50%;
  opacity: 0.4;
  animation: float 6s ease-in-out infinite;
}

.decoration-1 {
  width: 120px;
  height: 120px;
  background: linear-gradient(135deg, #FF6B9D, #FFB7C5);
  top: 10%;
  left: 5%;
  animation-delay: 0s;
}

.decoration-2 {
  width: 80px;
  height: 80px;
  background: linear-gradient(135deg, #FFD700, #FFE4B5);
  top: 20%;
  right: 10%;
  animation-delay: 1s;
}

.decoration-3 {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, #FFB7C5, #FFC0CB);
  bottom: 15%;
  left: 15%;
  animation-delay: 2s;
}

.decoration-4 {
  width: 100px;
  height: 100px;
  background: linear-gradient(135deg, #DDA0DD, #FFB7C5);
  bottom: 25%;
  right: 5%;
  animation-delay: 3s;
}

@keyframes float {
  0%, 100% {
    transform: translateY(0) rotate(0deg);
  }
  50% {
    transform: translateY(-20px) rotate(10deg);
  }
}

/* Login Card */
.login-card {
  width: 100%;
  max-width: 400px;
  padding: 48px 40px;
  background: rgba(255, 255, 255, 0.95);
  border-radius: 24px;
  box-shadow:
    0 4px 6px rgba(255, 107, 157, 0.1),
    0 10px 40px rgba(255, 107, 157, 0.15);
  position: relative;
  z-index: 10;
  backdrop-filter: blur(10px);
}

/* Header */
.login-header {
  text-align: center;
  margin-bottom: 36px;
}

.logo-area {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
}

.logo-icon {
  width: 80px;
  height: 80px;
  filter: drop-shadow(0 4px 8px rgba(255, 107, 157, 0.3));
}

.logo-area h1 {
  font-size: 24px;
  font-weight: 700;
  color: #FF6B9D;
  font-family: 'Nunito', 'Baloo 2', sans-serif;
  letter-spacing: 1px;
}

.subtitle {
  font-size: 14px;
  color: #BE185D;
  margin-top: 8px;
  opacity: 0.8;
}

/* Form */
.login-form {
  margin-bottom: 24px;
}

.input-wrapper {
  width: 100%;
}

/* Custom Input Styles */
:deep(.cute-input .el-input__wrapper) {
  border-radius: 16px;
  padding: 4px 16px;
  background: #FFF5F8;
  border: 2px solid transparent;
  box-shadow: none;
  transition: all 0.2s ease;
}

:deep(.cute-input .el-input__wrapper:hover) {
  border-color: #FFB7C5;
}

:deep(.cute-input .el-input__wrapper.is-focus) {
  border-color: #FF6B9D;
  background: #FFFFFF;
  box-shadow: 0 0 0 3px rgba(255, 107, 157, 0.15);
}

:deep(.cute-input .el-input__inner) {
  font-family: 'Nunito', sans-serif;
  color: #831843;
}

:deep(.cute-input .el-input__inner::placeholder) {
  color: #F472B6;
}

:deep(.cute-input .el-input__prefix .el-icon) {
  color: #FF6B9D;
}

/* Login Button */
.login-btn {
  width: 100%;
  height: 52px;
  font-size: 16px;
  font-weight: 600;
  font-family: 'Nunito', sans-serif;
  background: linear-gradient(135deg, #FF6B9D 0%, #FF8FAB 100%);
  border: none;
  border-radius: 26px;
  color: white;
  cursor: pointer;
  transition: all 0.2s ease;
  box-shadow: 0 4px 15px rgba(255, 107, 157, 0.4);
}

.login-btn:hover {
  transform: scale(1.02);
  box-shadow: 0 6px 20px rgba(255, 107, 157, 0.5);
}

.login-btn:active {
  transform: scale(0.98);
}

.login-btn:focus {
  outline: none;
  box-shadow: 0 0 0 3px rgba(255, 107, 157, 0.3);
}

/* Footer */
.login-footer {
  text-align: center;
  color: #BE185D;
  font-size: 14px;
  font-family: 'Nunito', sans-serif;
}

.register-link {
  color: #FF6B9D;
  text-decoration: none;
  font-weight: 600;
  margin-left: 8px;
  transition: color 0.2s ease;
}

.register-link:hover {
  color: #FF4081;
  text-decoration: underline;
}

/* Responsive */
@media (max-width: 480px) {
  .login-card {
    padding: 32px 24px;
  }

  .logo-icon {
    width: 64px;
    height: 64px;
  }

  .logo-area h1 {
    font-size: 20px;
  }
}
</style>

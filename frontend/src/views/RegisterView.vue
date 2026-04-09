<template>
  <div class="register-container">
    <!-- Floating decorations -->
    <div class="decoration decoration-1"></div>
    <div class="decoration decoration-2"></div>
    <div class="decoration decoration-3"></div>

    <div class="register-card">
      <!-- Header -->
      <div class="register-header">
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
          <h1>加入我们</h1>
        </div>
        <p class="subtitle">创建账号，开始探索联名活动</p>
      </div>

      <!-- Form -->
      <el-form ref="formRef" :model="form" :rules="rules" class="register-form">
        <el-form-item prop="username">
          <el-input
            v-model="form.username"
            placeholder="用户名"
            size="large"
            :prefix-icon="User"
            class="cute-input"
          />
        </el-form-item>

        <el-form-item prop="email">
          <el-input
            v-model="form.email"
            placeholder="邮箱"
            type="email"
            size="large"
            :prefix-icon="Message"
            class="cute-input"
          />
        </el-form-item>

        <el-form-item prop="password">
          <el-input
            v-model="form.password"
            type="password"
            placeholder="密码"
            size="large"
            :prefix-icon="Lock"
            show-password
            class="cute-input"
          />
        </el-form-item>

        <el-form-item prop="confirmPassword">
          <el-input
            v-model="form.confirmPassword"
            type="password"
            placeholder="确认密码"
            size="large"
            :prefix-icon="Lock"
            show-password
            class="cute-input"
          />
        </el-form-item>

        <el-form-item>
          <el-button
            type="primary"
            size="large"
            :loading="loading"
            class="register-btn"
            @click="handleRegister"
          >
            注册
          </el-button>
        </el-form-item>
      </el-form>

      <!-- Footer -->
      <div class="register-footer">
        <span>已有账号？</span>
        <router-link to="/login" class="login-link">立即登录</router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { User, Lock, Message } from '@element-plus/icons-vue'
import { useUserStore } from '../store/user'

const router = useRouter()
const userStore = useUserStore()
const formRef = ref()
const loading = ref(false)

const form = reactive({
  username: '',
  email: '',
  password: '',
  confirmPassword: ''
})

const validateConfirmPassword = (rule, value, callback) => {
  if (value !== form.password) {
    callback(new Error('两次输入的密码不一致'))
  } else {
    callback()
  }
}

const rules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' },
    { min: 3, max: 20, message: '用户名长度为3-20个字符', trigger: 'blur' }
  ],
  email: [
    { required: true, message: '请输入邮箱', trigger: 'blur' },
    { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' },
    { min: 6, message: '密码至少6个字符', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: '请确认密码', trigger: 'blur' },
    { validator: validateConfirmPassword, trigger: 'blur' }
  ]
}

async function handleRegister() {
  const valid = await formRef.value.validate().catch(() => false)
  if (!valid) return

  loading.value = true
  try {
    await userStore.register(form.username, form.email, form.password)
    ElMessage.success('注册成功，请登录')
    router.push('/login')
  } catch (error) {
    ElMessage.error(error.response?.data?.detail || '注册失败')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
:root {
  --primary: #FF6B9D;
  --secondary: #FFE4EC;
  --accent: #FFD700;
  --background: #FFF5F8;
  --text: #831843;
  --text-light: #BE185D;
}

.register-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #FFF5F8 0%, #FFE4EC 50%, #FFF0F5 100%);
  padding: 20px;
  position: relative;
  overflow: hidden;
}

.decoration {
  position: absolute;
  border-radius: 50%;
  opacity: 0.4;
  animation: float 6s ease-in-out infinite;
}

.decoration-1 {
  width: 100px;
  height: 100px;
  background: linear-gradient(135deg, #FF6B9D, #FFB7C5);
  top: 10%;
  right: 10%;
  animation-delay: 0s;
}

.decoration-2 {
  width: 70px;
  height: 70px;
  background: linear-gradient(135deg, #FFD700, #FFE4B5);
  bottom: 20%;
  left: 8%;
  animation-delay: 1.5s;
}

.decoration-3 {
  width: 90px;
  height: 90px;
  background: linear-gradient(135deg, #DDA0DD, #FFB7C5);
  bottom: 10%;
  right: 15%;
  animation-delay: 2.5s;
}

@keyframes float {
  0%, 100% {
    transform: translateY(0) rotate(0deg);
  }
  50% {
    transform: translateY(-20px) rotate(10deg);
  }
}

.register-card {
  width: 100%;
  max-width: 420px;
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

.register-header {
  text-align: center;
  margin-bottom: 32px;
}

.logo-area {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
}

.logo-icon {
  width: 72px;
  height: 72px;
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

.register-form {
  margin-bottom: 24px;
}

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

.register-btn {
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

.register-btn:hover {
  transform: scale(1.02);
  box-shadow: 0 6px 20px rgba(255, 107, 157, 0.5);
}

.register-btn:active {
  transform: scale(0.98);
}

.register-footer {
  text-align: center;
  color: #BE185D;
  font-size: 14px;
  font-family: 'Nunito', sans-serif;
}

.login-link {
  color: #FF6B9D;
  text-decoration: none;
  font-weight: 600;
  margin-left: 8px;
  transition: color 0.2s ease;
}

.login-link:hover {
  color: #FF4081;
  text-decoration: underline;
}

@media (max-width: 480px) {
  .register-card {
    padding: 32px 24px;
  }
}
</style>

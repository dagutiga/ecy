import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 10000
})

// 请求拦截器 - 添加token
api.interceptors.request.use(config => {
  const token = localStorage.getItem('ecy_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// 响应拦截器
api.interceptors.response.use(
  response => response.data,
  error => {
    if (error.response?.status === 401) {
      localStorage.removeItem('ecy_token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export default {
  // 用户相关
  login: (data) => api.post('/user/login', data, {
    headers: { 'Content-Type': 'multipart/form-data' }
  }),
  register: (data) => api.post('/user/register', data),
  getMe: () => api.get('/user/me'),

  // 活动相关
  getActivities: (params) => api.get('/activities', { params }),
  getActivity: (id) => api.get(`/activities/${id}`),
  createActivity: (data) => api.post('/activities', data),
}

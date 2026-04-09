<template>
  <div class="home-container">
    <div class="header">
      <div class="header-left">
        <h1>二次元联名活动</h1>
        <span class="subtitle">品牌 x 动漫 IP 联名信息</span>
      </div>
      <div class="header-right">
        <span class="username">{{ userStore.userInfo?.username }}</span>
        <el-button @click="handleLogout" link>退出</el-button>
      </div>
    </div>

    <div class="search-bar">
      <el-input
        v-model="searchKeyword"
        placeholder="搜索联名活动..."
        size="large"
        :prefix-icon="Search"
        clearable
        @input="handleSearch"
      />
      <el-select v-model="filterBrand" placeholder="品牌" clearable size="large" @change="handleSearch">
        <el-option label="全部" value="" />
        <el-option label="Luckin" value="Luckin" />
        <el-option label="McDonald's" value="McDonald's" />
        <el-option label="优衣库" value="优衣库" />
        <el-option label="Coco" value="Coco" />
      </el-select>
      <el-select v-model="filterIp" placeholder="IP类型" clearable size="large" @change="handleSearch">
        <el-option label="全部" value="" />
        <el-option label="海贼王" value="海贼王" />
        <el-option label="咒术回战" value="咒术回战" />
        <el-option label="EVA" value="EVA" />
        <el-option label="原神" value="原神" />
      </el-select>
    </div>

    <div class="activity-grid" v-loading="loading">
      <div
        v-for="activity in activities"
        :key="activity.id"
        class="activity-card"
        @click="goDetail(activity.id)"
      >
        <div class="card-image" :style="{ backgroundImage: `url(${activity.image_url || defaultImage})` }">
          <span class="source-tag">{{ activity.source }}</span>
        </div>
        <div class="card-content">
          <h3>{{ activity.title }}</h3>
          <div class="card-tags">
            <el-tag size="small">{{ activity.brand }}</el-tag>
            <el-tag size="small" type="warning">{{ activity.ip }}</el-tag>
          </div>
          <p class="card-desc">{{ activity.description }}</p>
          <div class="card-date" v-if="activity.start_date">
            {{ activity.start_date }} ~ {{ activity.end_date }}
          </div>
        </div>
      </div>
    </div>

    <el-empty v-if="!loading && activities.length === 0" description="暂无数据">
      <el-button type="primary" @click="loadActivities">刷新</el-button>
    </el-empty>

    <div class="pagination" v-if="total > 0">
      <el-pagination
        v-model:current-page="currentPage"
        :page-size="pageSize"
        :total="total"
        layout="prev, pager, next"
        @current-change="handlePageChange"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Search } from '@element-plus/icons-vue'
import { useUserStore } from '../store/user'
import api from '../api'

const router = useRouter()
const userStore = useUserStore()

const defaultImage = 'https://img.freepik.com/free-vector/anime-style-background_23-2150261550.jpg'

const loading = ref(false)
const activities = ref([])
const searchKeyword = ref('')
const filterBrand = ref('')
const filterIp = ref('')
const currentPage = ref(1)
const pageSize = ref(12)
const total = ref(0)

async function loadActivities() {
  loading.value = true
  try {
    const params = {
      skip: (currentPage.value - 1) * pageSize.value,
      limit: pageSize.value,
      keyword: searchKeyword.value || undefined,
      brand: filterBrand.value || undefined,
      ip: filterIp.value || undefined
    }
    const data = await api.getActivities(params)
    activities.value = data
    total.value = data.length // 简化，实际应从接口返回total
  } catch (error) {
    ElMessage.error('加载活动失败')
  } finally {
    loading.value = false
  }
}

function handleSearch() {
  currentPage.value = 1
  loadActivities()
}

function handlePageChange() {
  loadActivities()
}

function goDetail(id) {
  router.push(`/activity/${id}`)
}

function handleLogout() {
  userStore.logout()
  router.push('/login')
}

onMounted(() => {
  loadActivities()
})
</script>

<style scoped>
.home-container {
  min-height: 100vh;
  padding: 24px;
  max-width: 1400px;
  margin: 0 auto;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 32px;
  padding-bottom: 16px;
  border-bottom: 1px solid rgba(255,255,255,0.1);
}

.header-left h1 {
  font-size: 28px;
  color: #00d4ff;
  margin-bottom: 4px;
}

.header-left .subtitle {
  font-size: 14px;
  color: #8892a0;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 16px;
}

.username {
  color: #e0e6ed;
}

.search-bar {
  display: flex;
  gap: 16px;
  margin-bottom: 32px;
}

.search-bar .el-input {
  flex: 1;
  max-width: 400px;
}

.activity-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 24px;
  min-height: 400px;
}

.activity-card {
  background: rgba(255,255,255,0.05);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 12px;
  overflow: hidden;
  cursor: pointer;
  transition: all 0.3s;
}

.activity-card:hover {
  transform: translateY(-4px);
  border-color: #00d4ff;
  box-shadow: 0 8px 32px rgba(0,212,255,0.15);
}

.card-image {
  height: 160px;
  background-size: cover;
  background-position: center;
  position: relative;
  background-color: #1a2332;
}

.source-tag {
  position: absolute;
  top: 12px;
  right: 12px;
  background: rgba(0,0,0,0.6);
  color: #fff;
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
}

.card-content {
  padding: 16px;
}

.card-content h3 {
  font-size: 16px;
  color: #e0e6ed;
  margin-bottom: 12px;
}

.card-tags {
  display: flex;
  gap: 8px;
  margin-bottom: 12px;
}

.card-desc {
  font-size: 14px;
  color: #8892a0;
  line-height: 1.5;
  margin-bottom: 12px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.card-date {
  font-size: 12px;
  color: #00d4ff;
}

.pagination {
  display: flex;
  justify-content: center;
  margin-top: 32px;
}
</style>

<template>
  <div class="detail-container">
    <el-button link @click="router.back()">
      <el-icon><Back /></el-icon> 返回
    </el-button>

    <div class="detail-content" v-loading="loading">
      <div class="detail-header">
        <div class="header-info">
          <h1>{{ activity?.title }}</h1>
          <div class="tags">
            <el-tag>{{ activity?.brand }}</el-tag>
            <el-tag type="warning">{{ activity?.ip }}</el-tag>
            <el-tag type="info">{{ activity?.source }}</el-tag>
          </div>
        </div>
      </div>

      <div class="detail-body">
        <div class="detail-image" v-if="activity?.image_url">
          <img :src="activity.image_url" :alt="activity.title" />
        </div>

        <div class="detail-info">
          <el-descriptions :column="1" border>
            <el-descriptions-item label="品牌">
              {{ activity?.brand }}
            </el-descriptions-item>
            <el-descriptions-item label="IP">
              {{ activity?.ip }}
            </el-descriptions-item>
            <el-descriptions-item label="开始日期" v-if="activity?.start_date">
              {{ activity?.start_date }}
            </el-descriptions-item>
            <el-descriptions-item label="结束日期" v-if="activity?.end_date">
              {{ activity?.end_date }}
            </el-descriptions-item>
            <el-descriptions-item label="来源">
              {{ activity?.source }}
            </el-descriptions-item>
          </el-descriptions>

          <div class="detail-description">
            <h3>活动详情</h3>
            <p>{{ activity?.description || '暂无详细描述' }}</p>
          </div>

          <div class="detail-actions" v-if="activity?.url">
            <el-button type="primary" tag="a" :href="activity.url" target="_blank">
              查看原文链接
            </el-button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Back } from '@element-plus/icons-vue'
import api from '../api'

const route = useRoute()
const router = useRouter()

const loading = ref(false)
const activity = ref(null)

async function loadActivity() {
  loading.value = true
  try {
    activity.value = await api.getActivity(route.params.id)
  } catch (error) {
    ElMessage.error('加载活动详情失败')
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadActivity()
})
</script>

<style scoped>
.detail-container {
  min-height: 100vh;
  padding: 24px;
  max-width: 1000px;
  margin: 0 auto;
}

.detail-content {
  margin-top: 24px;
  background: rgba(255,255,255,0.05);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 16px;
  padding: 32px;
}

.detail-header {
  margin-bottom: 32px;
  padding-bottom: 24px;
  border-bottom: 1px solid rgba(255,255,255,0.1);
}

.detail-header h1 {
  font-size: 28px;
  color: #00d4ff;
  margin-bottom: 16px;
}

.tags {
  display: flex;
  gap: 8px;
}

.detail-body {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 32px;
}

.detail-image img {
  width: 100%;
  border-radius: 12px;
}

.detail-info {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.detail-description h3 {
  font-size: 18px;
  color: #e0e6ed;
  margin-bottom: 12px;
}

.detail-description p {
  font-size: 14px;
  color: #8892a0;
  line-height: 1.8;
}

.detail-actions {
  margin-top: auto;
}

@media (max-width: 768px) {
  .detail-body {
    grid-template-columns: 1fr;
  }
}
</style>

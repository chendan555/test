<!-- evaluation-ui/src/components/LogList.vue -->
<template>
  <div class="log-list">
    <div class="log-header">
      <span class="log-title">实时日志</span>
      <el-button size="small" @click="$emit('clear')">清空</el-button>
    </div>
    <!-- 筛选栏 -->
    <div class="filter-bar">
      <el-select v-model="filters.time" size="small" style="width: 120px;">
        <el-option label="最近5分钟" value="5min" />
        <el-option label="最近15分钟" value="15min" />
        <el-option label="最近30分钟" value="30min" />
        <el-option label="最近1小时" value="1h" />
        <el-option label="全部" value="all" />
      </el-select>
      <el-select v-model="filters.action" size="small" style="width: 100px;">
        <el-option label="全部" value="all" />
        <el-option label="命中" value="hit" />
        <el-option label="发射" value="fire" />
        <el-option label="移动" value="move" />
      </el-select>
      <el-input
        v-model="filters.keyword"
        size="small"
        placeholder="搜索日志内容..."
        style="flex: 1;"
      >
        <template #append>
          <el-button>搜索</el-button>
        </template>
      </el-input>
    </div>
    <!-- 日志列表 -->
    <div class="log-content" ref="logContainer">
      <div v-for="(log, index) in filteredLogs" :key="index" class="log-item">
        <span class="log-time">{{ log.time }}</span>
        <el-tag :type="getTagType(log.action)" size="small">{{ getActionLabel(log.action) }}</el-tag>
        <span class="log-message">{{ log.message }}</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'

interface LogItem {
  time: string
  action: string
  message: string
}

const props = defineProps<{
  logs: LogItem[]
}>()

defineEmits(['clear'])

const filters = ref({
  time: '5min',
  action: 'all',
  keyword: ''
})

const filteredLogs = computed(() => {
  return props.logs.filter(log => {
    if (filters.value.action !== 'all' && log.action !== filters.value.action) return false
    if (filters.value.keyword && !log.message.includes(filters.value.keyword)) return false
    return true
  })
})

const getTagType = (action: string) => {
  const map: Record<string, string> = { hit: 'success', fire: 'danger', move: '' }
  return map[action] || 'info'
}

const getActionLabel = (action: string) => {
  const map: Record<string, string> = { hit: '命中', fire: '发射', move: '移动' }
  return map[action] || action
}
</script>

<style scoped>
.log-list {
  border: 1px solid #eee;
  border-radius: 6px;
  padding: 16px;
}
.log-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}
.log-title {
  font-size: 14px;
  font-weight: 500;
  color: #333;
}
.filter-bar {
  display: flex;
  gap: 12px;
  margin-bottom: 12px;
}
.log-content {
  max-height: 200px;
  overflow-y: auto;
}
.log-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 8px 0;
  border-bottom: 1px solid #f5f5f5;
}
.log-time {
  font-size: 12px;
  color: #999;
  min-width: 60px;
}
.log-message {
  font-size: 13px;
  color: #666;
}
</style>

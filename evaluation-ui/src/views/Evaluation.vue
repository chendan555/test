<!-- evaluation-ui/src/views/Evaluation.vue -->
<template>
  <div class="evaluation-page">
    <!-- 顶部选择栏 -->
    <div class="top-bar">
      <el-select v-model="selectedInstance" placeholder="选择实例" @change="handleInstanceChange">
        <el-option label="实例 001" value="001" />
        <el-option label="实例 002" value="002" />
        <el-option label="实例 003" value="003" />
      </el-select>
      <div class="connection-status">
        <span class="status-dot" :class="{ online: isConnected }"></span>
        <span>{{ isConnected ? '已连接' : '未连接' }}</span>
      </div>
    </div>

    <!-- 弹药统计（WebSocket 推送） -->
    <div class="stats-row">
      <AmmoCards side="red" :ammoTypes="statsData?.red?.ammoTypes || []" />
      <AmmoCards side="blue" :ammoTypes="statsData?.blue?.ammoTypes || []" />
    </div>

    <!-- 装备部署树（REST 接口获取） -->
    <div class="tree-row">
      <EquipTree side="red" :tree="redTree" />
      <EquipTree side="blue" :tree="blueTree" />
    </div>

    <!-- 日志列表（WebSocket 推送） -->
    <LogList :logs="logs" @clear="logs = []" />
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch, onMounted } from 'vue'
import axios from 'axios'
import AmmoCards from '../components/AmmoCards.vue'
import EquipTree from '../components/EquipTree.vue'
import LogList from '../components/LogList.vue'
import { useWebSocket } from '../composables/useWebSocket'

// --- 接口定义 ---

interface AmmoType {
  type: string
  fire: number
  hit: number
  hitRate: number
}

interface LogItem {
  time: string
  action: string
  message: string
}

interface TreeNode {
  name: string
  children?: TreeNode[]
  x?: number
  y?: number
}

interface DeploymentData {
  red: TreeNode
  blue: TreeNode
}

interface StatsData {
  red: { ammoTypes: AmmoType[] }
  blue: { ammoTypes: AmmoType[] }
}

// --- 常量 ---

const API_BASE = 'http://localhost:8082/api/evaluation'
const WS_URL = 'ws://localhost:8082/ws/evaluation'

// --- 响应式状态 ---

const selectedInstance = ref('001')
const deploymentData = ref<DeploymentData | null>(null)
const statsData = ref<StatsData | null>(null)
const logs = ref<LogItem[]>([])

// --- WebSocket ---

const { isConnected, lastMessage, connect, disconnect, unsubscribe } = useWebSocket<StatsData | LogItem>(WS_URL)

// 监听 WebSocket 消息（弹药数据、日志）
watch(lastMessage, (msg) => {
  if (msg?.type === 'stats') {
    statsData.value = msg.data as StatsData
  } else if (msg?.type === 'log') {
    logs.value.unshift(msg.data as LogItem)
    if (logs.value.length > 100) logs.value.pop()
  }
})

// --- 获取部署数据（REST） ---

const fetchDeployment = async (instanceId: string) => {
  try {
    const res = await axios.get(`${API_BASE}/deployment`, {
      params: { instanceId }
    })
    if (res.data.success) {
      deploymentData.value = res.data.data
    }
  } catch (err) {
    console.error('获取部署数据失败:', err)
  }
}

// --- 切换实例 ---

const handleInstanceChange = (instanceId: string) => {
  // 重新获取部署数据
  fetchDeployment(instanceId)

  // 重新连接 WebSocket
  unsubscribe()
  disconnect()
  statsData.value = null
  logs.value = []
  connect(instanceId)
}

// --- 初始加载 ---

onMounted(() => {
  fetchDeployment(selectedInstance.value)
  connect(selectedInstance.value)
})

// --- 递归转换树节点 ---

const mapTreeNode = (node: TreeNode): Record<string, unknown> => ({
  name: node.name,
  expanded: true,
  x: node.x,
  y: node.y,
  children: node.children?.map(mapTreeNode) ?? []
})

const redTree = computed(() => {
  const deployment = deploymentData.value?.red
  if (!deployment) return []
  return deployment.children?.map(mapTreeNode) ?? []
})

const blueTree = computed(() => {
  const deployment = deploymentData.value?.blue
  if (!deployment) return []
  return deployment.children?.map(mapTreeNode) ?? []
})
</script>

<style scoped>
.evaluation-page {
  padding: 20px;
  background: #fff;
  min-height: 100vh;
}
.top-bar {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
}
.connection-status {
  margin-left: auto;
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
  color: #666;
}
.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #ccc;
}
.status-dot.online {
  background: #52c41a;
}
.stats-row,
.tree-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  margin-bottom: 20px;
}
</style>

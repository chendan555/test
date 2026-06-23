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

    <!-- 弹药统计 -->
    <div class="stats-row">
      <AmmoCards side="red" :ammoTypes="statsData?.red?.ammoTypes || []" />
      <AmmoCards side="blue" :ammoTypes="statsData?.blue?.ammoTypes || []" />
    </div>

    <!-- 装备部署树 -->
    <div class="tree-row">
      <EquipTree side="red" :tree="redTree" />
      <EquipTree side="blue" :tree="blueTree" />
    </div>

    <!-- 轨迹图 -->
    <TrajectoryChart :trajectory="statsData?.trajectory || []" />

    <!-- 日志列表 -->
    <LogList :logs="logs" @clear="logs = []" />
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import AmmoCards from '../components/AmmoCards.vue'
import EquipTree from '../components/EquipTree.vue'
import TrajectoryChart from '../components/TrajectoryChart.vue'
import LogList from '../components/LogList.vue'
import { useWebSocket } from '../composables/useWebSocket'

// --- 接口定义 ---

interface AmmoType {
  type: string
  fire: number
  hit: number
  hitRate: number
}

interface TrajectoryPoint {
  equipId: string
  side: string
  time: string
  x: number
  y: number
}

interface LogItem {
  time: string
  action: string
  message: string
}

/** 与后端 TreeNode 保持一致的递归结构 */
interface TreeNode {
  name: string
  children?: TreeNode[]
  x?: number
  y?: number
}

interface SideData {
  ammoTypes: AmmoType[]
}

interface Deployment {
  red: TreeNode
  blue: TreeNode
}

interface StatsData {
  red: SideData
  blue: SideData
  trajectory: TrajectoryPoint[]
  deployment: Deployment
}

// --- 响应式状态 ---

const selectedInstance = ref('001')
const statsData = ref<StatsData | null>(null)
const logs = ref<LogItem[]>([])

const { isConnected, lastMessage, connect, disconnect, unsubscribe } = useWebSocket<StatsData | LogItem>('ws://localhost:8082/ws/evaluation')

watch(lastMessage, (msg) => {
  if (msg?.type === 'stats') {
    statsData.value = msg.data as StatsData
  } else if (msg?.type === 'log') {
    logs.value.unshift(msg.data as LogItem)
    if (logs.value.length > 100) logs.value.pop()
  }
})

const handleInstanceChange = (instanceId: string) => {
  unsubscribe() // 先通知服务器取消旧订阅
  disconnect()
  connect(instanceId)
}

// 初始连接
connect(selectedInstance.value)

/** 递归转换后端 TreeNode 为前端树节点格式（与 EquipTree 组件约定一致） */
const mapTreeNode = (node: TreeNode): Record<string, unknown> => ({
  name: node.name,
  expanded: true,
  x: node.x,
  y: node.y,
  children: node.children?.map(mapTreeNode) ?? []
})

const redTree = computed(() => {
  const deployment = statsData.value?.deployment?.red
  if (!deployment) return []
  return deployment.children?.map(mapTreeNode) ?? []
})

const blueTree = computed(() => {
  const deployment = statsData.value?.deployment?.blue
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

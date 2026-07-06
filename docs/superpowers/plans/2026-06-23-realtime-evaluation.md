# 实时评估页面实现计划

> **面向 AI 代理的工作者：** 必需子技能：使用 superpowers:subagent-driven-development（推荐）或 superpowers:executing-plans 逐任务实现此计划。步骤使用复选框（`- [ ]`）语法来跟踪进度。

**目标：** 为 log-collector 系统添加实时评估仪表盘页面，展示红蓝方弹药统计、装备部署树、轨迹图和实时日志

**架构：** 前端使用 Vue 3 + Element Plus + ECharts，通过 WebSocket 接收实时数据；后端在 Spring Boot 中添加 WebSocket 端点提供数据推送

**技术栈：** Vue 3, Element Plus, ECharts, WebSocket, Spring Boot

---

## 文件结构

### 后端（Spring Boot）
- `src/main/java/.../websocket/EvaluationWebSocketHandler.java` — WebSocket 处理器
- `src/main/java/.../controller/EvaluationController.java` — REST API 控制器
- `src/main/java/.../model/EvaluationData.java` — 数据模型

### 前端（Vue 3）
- `evaluation-ui/` — Vue 项目根目录
- `evaluation-ui/src/views/Evaluation.vue` — 评估页面主组件
- `evaluation-ui/src/components/AmmoCards.vue` — 弹药统计卡片
- `evaluation-ui/src/components/EquipTree.vue` — 红蓝方装备树
- `evaluation-ui/src/components/TrajectoryChart.vue` — 装备轨迹图
- `evaluation-ui/src/components/LogList.vue` — 实时日志列表
- `evaluation-ui/src/components/AmmoDetail.vue` — 弹药详情弹窗
- `evaluation-ui/src/composables/useWebSocket.ts` — WebSocket 封装
- `evaluation-ui/src/api/evaluation.ts` — API 接口

---

## 任务 1：Spring Boot WebSocket 端点

**文件：**
- 创建：`log-collector/src/main/java/.../websocket/EvaluationWebSocketHandler.java`
- 创建：`log-collector/src/main/java/.../model/EvaluationData.java`

- [ ] **步骤 1：创建数据模型**

```java
// EvaluationData.java
package com.example.logcollector.model;

import lombok.Data;
import java.util.List;

@Data
public class EvaluationData {
    private String type;
    private String instanceId;
    private Object data;

    @Data
    public static class StatsData {
        private SideData red;
        private SideData blue;
        private List<TrajectoryPoint> trajectory;
        private DeploymentData deployment;
    }

    @Data
    public static class SideData {
        private List<AmmoType> ammoTypes;
    }

    @Data
    public static class AmmoType {
        private String type;
        private int fire;
        private int hit;
        private double hitRate;
    }

    @Data
    public static class TrajectoryPoint {
        private String equipId;
        private String side;
        private String time;
        private int x;
        private int y;
    }

    @Data
    public static class DeploymentData {
        private TreeNode red;
        private TreeNode blue;
    }

    @Data
    public static class TreeNode {
        private String name;
        private List<TreeNode> children;
        private Integer x;
        private Integer y;
    }
}
```

- [ ] **步骤 2：创建 WebSocket 处理器**

```java
// EvaluationWebSocketHandler.java
package com.example.logcollector.websocket;

import com.example.logcollector.model.EvaluationData;
import com.example.logcollector.model.EvaluationData.*;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.stereotype.Component;
import org.springframework.web.socket.*;
import org.springframework.web.socket.handler.TextWebSocketHandler;

import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

@Component
public class EvaluationWebSocketHandler extends TextWebSocketHandler {

    private final ObjectMapper objectMapper = new ObjectMapper();
    private final Map<String, List<WebSocketSession>> subscriptions = new ConcurrentHashMap<>();

    @Override
    public void afterConnectionEstablished(WebSocketSession session) {
        System.out.println("WebSocket connected: " + session.getId());
    }

    @Override
    protected void handleTextMessage(WebSocketSession session, TextMessage message) throws Exception {
        Map<String, String> payload = objectMapper.readValue(message.getPayload(), Map.class);
        String action = payload.get("action");
        String instanceId = payload.get("instanceId");

        if ("subscribe".equals(action) && instanceId != null) {
            subscriptions.computeIfAbsent(instanceId, k -> new ArrayList<>()).add(session);
            // 发送初始数据
            sendInitialData(session, instanceId);
        }
    }

    private void sendInitialData(WebSocketSession session, String instanceId) throws Exception {
        StatsData stats = generateMockStats();
        EvaluationData response = new EvaluationData();
        response.setType("stats");
        response.setInstanceId(instanceId);
        response.setData(stats);
        session.sendMessage(new TextMessage(objectMapper.writeValueAsString(response)));
    }

    private StatsData generateMockStats() {
        StatsData stats = new StatsData();
        SideData red = new SideData();
        red.setAmmoTypes(List.of(
            new AmmoType("A", 320, 288, 90.0),
            new AmmoType("B", 280, 252, 90.0),
            new AmmoType("C", 450, 405, 90.0)
        ));
        stats.setRed(red);

        SideData blue = new SideData();
        blue.setAmmoTypes(List.of(
            new AmmoType("X", 180, 153, 85.0),
            new AmmoType("Y", 200, 176, 88.0),
            new AmmoType("Z", 160, 140, 87.5)
        ));
        stats.setBlue(blue);
        return stats;
    }

    @Override
    public void afterConnectionClosed(WebSocketSession session, CloseStatus status) {
        subscriptions.values().forEach(list -> list.remove(session));
    }
}
```

- [ ] **步骤 3：注册 WebSocket 端点**

在 Spring Boot 配置类中添加：
```java
@Configuration
@EnableWebSocket
public class WebSocketConfig implements WebSocketConfigurer {
    @Autowired
    private EvaluationWebSocketHandler handler;

    @Override
    public void registerWebSocketHandlers(WebSocketHandlerRegistry registry) {
        registry.addHandler(handler, "/ws/evaluation").setAllowedOrigins("*");
    }
}
```

- [ ] **步骤 4：Commit**

```bash
git add log-collector/src/main/java/
git commit -m "feat: add WebSocket endpoint for evaluation"
```

---

## 任务 2：Vue 项目初始化

**文件：**
- 创建：`evaluation-ui/` 项目目录

- [ ] **步骤 1：创建 Vue 项目**

```bash
cd d:/project/ai/vs/test
npm create vite@latest evaluation-ui -- --template vue-ts
cd evaluation-ui
npm install
```

- [ ] **步骤 2：安装依赖**

```bash
npm install element-plus @element-plus/icons-vue echarts vue-echarts axios
```

- [ ] **步骤 3：配置 Element Plus**

```typescript
// evaluation-ui/src/main.ts
import { createApp } from 'vue'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import App from './App.vue'
import router from './router'

const app = createApp(App)
app.use(ElementPlus)
app.use(router)
app.mount('#app')
```

- [ ] **步骤 4：创建路由**

```typescript
// evaluation-ui/src/router/index.ts
import { createRouter, createWebHistory } from 'vue-router'
import Evaluation from '../views/Evaluation.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', redirect: '/evaluation' },
    { path: '/evaluation', component: Evaluation }
  ]
})

export default router
```

- [ ] **步骤 5：Commit**

```bash
git add evaluation-ui/
git commit -m "feat: initialize Vue project with Element Plus and ECharts"
```

---

## 任务 3：WebSocket Composable

**文件：**
- 创建：`evaluation-ui/src/composables/useWebSocket.ts`

- [ ] **步骤 1：创建 WebSocket 封装**

```typescript
// evaluation-ui/src/composables/useWebSocket.ts
import { ref, onUnmounted } from 'vue'

export function useWebSocket(url: string) {
  const isConnected = ref(false)
  const lastMessage = ref<any>(null)
  let ws: WebSocket | null = null

  const connect = (instanceId: string) => {
    ws = new WebSocket(url)

    ws.onopen = () => {
      isConnected.value = true
      // 订阅实例
      ws?.send(JSON.stringify({ action: 'subscribe', instanceId }))
    }

    ws.onmessage = (event) => {
      lastMessage.value = JSON.parse(event.data)
    }

    ws.onclose = () => {
      isConnected.value = false
    }

    ws.onerror = (error) => {
      console.error('WebSocket error:', error)
      isConnected.value = false
    }
  }

  const disconnect = () => {
    ws?.close()
    ws = null
  }

  onUnmounted(() => {
    disconnect()
  })

  return { isConnected, lastMessage, connect, disconnect }
}
```

- [ ] **步骤 2：Commit**

```bash
git add evaluation-ui/src/composables/
git commit -m "feat: add WebSocket composable"
```

---

## 任务 4：弹药统计卡片组件

**文件：**
- 创建：`evaluation-ui/src/components/AmmoCards.vue`
- 创建：`evaluation-ui/src/components/AmmoDetail.vue`

- [ ] **步骤 1：创建 AmmoDetail 弹窗组件**

```vue
<!-- evaluation-ui/src/components/AmmoDetail.vue -->
<template>
  <el-dialog v-model="visible" :title="`${ammoType} 发射记录`" width="600px">
    <el-table :data="records" style="width: 100%">
      <el-table-column prop="time" label="时间" width="80" />
      <el-table-column prop="equip" label="发射装备" width="100" />
      <el-table-column prop="target" label="目标" width="100" />
      <el-table-column prop="result" label="结果" width="80">
        <template #default="{ row }">
          <el-tag :type="row.result === '命中' ? 'success' : 'danger'" size="small">
            {{ row.result }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="damage" label="伤害" width="80" />
    </el-table>
  </el-dialog>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const visible = ref(false)
const ammoType = ref('')
const records = ref<any[]>([])

const open = (type: string, data: any[]) => {
  ammoType.value = type
  records.value = data
  visible.value = true
}

defineExpose({ open })
</script>
```

- [ ] **步骤 2：创建 AmmoCards 组件**

```vue
<!-- evaluation-ui/src/components/AmmoCards.vue -->
<template>
  <div class="ammo-cards">
    <div class="cards-header">
      <span class="side-dot" :style="{ background: side === 'red' ? '#ff4d4f' : '#1890ff' }"></span>
      <span class="side-title">{{ side === 'red' ? '红方' : '蓝方' }}弹药统计</span>
      <span class="hint">点击卡片查看详情</span>
    </div>
    <div class="cards-scroll" ref="scrollContainer">
      <div
        v-for="ammo in ammoTypes"
        :key="ammo.type"
        class="ammo-card"
        @click="handleClick(ammo)"
      >
        <div class="card-title">型号 {{ ammo.type }}</div>
        <div class="card-row">
          <span class="label">发射</span>
          <span class="value">{{ ammo.fire }}</span>
        </div>
        <div class="card-row">
          <span class="label">命中</span>
          <span class="value hit">{{ ammo.hit }}</span>
        </div>
        <div class="card-rate">{{ ammo.hitRate }}%</div>
      </div>
    </div>
    <AmmoDetail ref="detailRef" />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import AmmoDetail from './AmmoDetail.vue'

interface AmmoType {
  type: string
  fire: number
  hit: number
  hitRate: number
}

const props = defineProps<{
  side: 'red' | 'blue'
  ammoTypes: AmmoType[]
}>()

const detailRef = ref<InstanceType<typeof AmmoDetail>>()

const handleClick = (ammo: AmmoType) => {
  // 模拟详情数据
  const mockRecords = [
    { time: '22:10:32', equip: `装备${ammo.type}`, target: '敌方装备', result: '命中', damage: -35 },
    { time: '22:09:15', equip: `装备${ammo.type}`, target: '敌方装备', result: '命中', damage: -42 },
    { time: '22:08:41', equip: `装备${ammo.type}`, target: '敌方装备', result: '未命中', damage: '-' },
  ]
  detailRef.value?.open(ammo.type, mockRecords)
}
</script>

<style scoped>
.ammo-cards {
  border: 1px solid #eee;
  border-radius: 6px;
  padding: 16px;
}
.cards-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 14px;
}
.side-dot {
  width: 10px;
  height: 10px;
  border-radius: 2px;
}
.side-title {
  font-size: 14px;
  font-weight: 500;
  color: #333;
}
.hint {
  margin-left: auto;
  font-size: 11px;
  color: #999;
}
.cards-scroll {
  overflow-x: auto;
  white-space: nowrap;
  padding-bottom: 8px;
}
.ammo-card {
  display: inline-block;
  min-width: 100px;
  background: #fafafa;
  border-radius: 4px;
  padding: 10px;
  margin-right: 10px;
  cursor: pointer;
  border: 1px solid transparent;
  transition: border-color 0.2s;
}
.ammo-card:hover {
  border-color: #1890ff;
}
.card-title {
  font-size: 12px;
  color: #666;
  margin-bottom: 6px;
}
.card-row {
  font-size: 11px;
  color: #999;
}
.card-row .value {
  color: #333;
  font-weight: 500;
}
.card-row .hit {
  color: #52c41a;
}
.card-rate {
  font-size: 13px;
  color: #1890ff;
  font-weight: 600;
  margin-top: 4px;
}
</style>
```

- [ ] **步骤 3：Commit**

```bash
git add evaluation-ui/src/components/AmmoCards.vue evaluation-ui/src/components/AmmoDetail.vue
git commit -m "feat: add ammo cards component with detail dialog"
```

---

## 任务 5：装备树组件

**文件：**
- 创建：`evaluation-ui/src/components/EquipTree.vue`

- [ ] **步骤 1：创建 EquipTree 组件**

```vue
<!-- evaluation-ui/src/components/EquipTree.vue -->
<template>
  <div class="equip-tree">
    <div class="tree-header">
      <span class="side-dot" :style="{ background: side === 'red' ? '#ff4d4f' : '#1890ff' }"></span>
      <span class="side-title">{{ side === 'red' ? '红方' : '蓝方' }}部署</span>
    </div>
    <div class="tree-content">
      <div v-for="(group, index) in tree" :key="index" class="tree-group">
        <div class="group-header" @click="group.expanded = !group.expanded">
          <span class="expand-icon">{{ group.expanded ? '▼' : '▶' }}</span>
          <span class="group-name">{{ group.name }}</span>
        </div>
        <div v-if="group.expanded" class="group-children">
          <div
            v-for="(child, ci) in group.children"
            :key="ci"
            class="tree-item"
          >
            <span class="item-prefix">{{ ci === group.children.length - 1 ? '└─' : '├─' }}</span>
            <span class="item-name" :style="{ color: side === 'red' ? '#ff4d4f' : '#1890ff' }">{{ child.name }}</span>
            <span v-if="child.x" class="item-pos">({{ child.x }}, {{ child.y }})</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { reactive } from 'vue'

interface TreeNode {
  name: string
  x?: number
  y?: number
}

interface TreeGroup {
  name: string
  expanded: boolean
  children: TreeNode[]
}

defineProps<{
  side: 'red' | 'blue'
  tree: TreeGroup[]
}>()
</script>

<style scoped>
.equip-tree {
  border: 1px solid #eee;
  border-radius: 6px;
  padding: 16px;
}
.tree-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 16px;
}
.side-dot {
  width: 10px;
  height: 10px;
  border-radius: 2px;
}
.side-title {
  font-size: 14px;
  font-weight: 500;
  color: #333;
}
.tree-content {
  font-family: monospace;
  font-size: 13px;
  color: #666;
  line-height: 1.8;
  max-height: 180px;
  overflow-y: auto;
}
.group-header {
  cursor: pointer;
}
.expand-icon {
  color: #999;
}
.group-name {
  font-weight: 500;
  color: #333;
}
.group-children {
  padding-left: 20px;
}
.tree-item {
  white-space: nowrap;
}
.item-prefix {
  color: #999;
}
.item-pos {
  color: #999;
  font-size: 11px;
  margin-left: 4px;
}
</style>
```

- [ ] **步骤 2：Commit**

```bash
git add evaluation-ui/src/components/EquipTree.vue
git commit -m "feat: add equipment tree component"
```

---

## 任务 6：轨迹图组件

**文件：**
- 创建：`evaluation-ui/src/components/TrajectoryChart.vue`

- [ ] **步骤 1：创建 TrajectoryChart 组件**

```vue
<!-- evaluation-ui/src/components/TrajectoryChart.vue -->
<template>
  <div class="trajectory-chart">
    <div class="chart-header">
      <span class="chart-title">装备坐标轨迹</span>
      <div class="legend">
        <span class="legend-item">
          <span class="legend-line" style="background: #ff4d4f;"></span>
          <span>红方装备</span>
        </span>
        <span class="legend-item">
          <span class="legend-line" style="background: #1890ff;"></span>
          <span>蓝方装备</span>
        </span>
      </div>
    </div>
    <v-chart class="chart" :option="chartOption" autoresize />
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import VChart from 'vue-echarts'
import { use } from 'echarts/core'
import { LineChart } from 'echarts/charts'
import { GridComponent, TooltipComponent, LegendComponent } from 'echarts/components'
import { CanvasRenderer } from 'echarts/renderers'

use([LineChart, GridComponent, TooltipComponent, LegendComponent, CanvasRenderer])

interface TrajectoryPoint {
  equipId: string
  side: string
  time: string
  x: number
  y: number
}

const props = defineProps<{
  trajectory: TrajectoryPoint[]
}>()

const chartOption = computed(() => {
  const redEquips = [...new Set(props.trajectory.filter(t => t.side === 'red').map(t => t.equipId))]
  const blueEquips = [...new Set(props.trajectory.filter(t => t.side === 'blue').map(t => t.equipId))]

  const series: any[] = []

  redEquips.forEach(equipId => {
    const points = props.trajectory.filter(t => t.equipId === equipId && t.side === 'red')
    series.push({
      name: equipId,
      type: 'line',
      data: points.map(p => [p.x, p.y]),
      lineStyle: { color: '#ff4d4f', width: 2 },
      itemStyle: { color: '#ff4d4f' },
      symbol: 'circle',
      symbolSize: 6
    })
  })

  blueEquips.forEach(equipId => {
    const points = props.trajectory.filter(t => t.equipId === equipId && t.side === 'blue')
    series.push({
      name: equipId,
      type: 'line',
      data: points.map(p => [p.x, p.y]),
      lineStyle: { color: '#1890ff', width: 2 },
      itemStyle: { color: '#1890ff' },
      symbol: 'circle',
      symbolSize: 6
    })
  })

  return {
    grid: { left: 40, right: 60, top: 10, bottom: 30 },
    xAxis: { type: 'value', axisLine: { lineStyle: { color: '#eee' } } },
    yAxis: { type: 'value', axisLine: { lineStyle: { color: '#eee' } } },
    tooltip: { trigger: 'item' },
    series
  }
})
</script>

<style scoped>
.trajectory-chart {
  border: 1px solid #eee;
  border-radius: 6px;
  padding: 16px;
}
.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}
.chart-title {
  font-size: 14px;
  font-weight: 500;
  color: #333;
}
.legend {
  display: flex;
  gap: 16px;
  font-size: 12px;
  color: #666;
}
.legend-item {
  display: flex;
  align-items: center;
  gap: 4px;
}
.legend-line {
  width: 12px;
  height: 3px;
  border-radius: 2px;
}
.chart {
  height: 200px;
  background: #fafafa;
  border-radius: 4px;
}
</style>
```

- [ ] **步骤 2：Commit**

```bash
git add evaluation-ui/src/components/TrajectoryChart.vue
git commit -m "feat: add trajectory chart component"
```

---

## 任务 7：日志列表组件

**文件：**
- 创建：`evaluation-ui/src/components/LogList.vue`

- [ ] **步骤 1：创建 LogList 组件**

```vue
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
```

- [ ] **步骤 2：Commit**

```bash
git add evaluation-ui/src/components/LogList.vue
git commit -m "feat: add log list component with filters"
```

---

## 任务 8：评估页面主组件

**文件：**
- 创建：`evaluation-ui/src/views/Evaluation.vue`

- [ ] **步骤 1：创建 Evaluation 页面**

```vue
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

const selectedInstance = ref('001')
const statsData = ref<any>(null)
const logs = ref<any[]>([])

const { isConnected, lastMessage, connect, disconnect } = useWebSocket('ws://localhost:8080/ws/evaluation')

watch(lastMessage, (msg) => {
  if (msg?.type === 'stats') {
    statsData.value = msg.data
  } else if (msg?.type === 'log') {
    logs.value.unshift(msg.data)
    if (logs.value.length > 100) logs.value.pop()
  }
})

const handleInstanceChange = (instanceId: string) => {
  disconnect()
  connect(instanceId)
}

// 初始连接
connect(selectedInstance.value)

const redTree = computed(() => {
  const deployment = statsData.value?.deployment?.red
  if (!deployment) return []
  return deployment.children.map((group: any) => ({
    name: group.name,
    expanded: true,
    children: group.children.map((child: any) => ({
      name: child.name,
      x: child.x,
      y: child.y
    }))
  }))
})

const blueTree = computed(() => {
  const deployment = statsData.value?.deployment?.blue
  if (!deployment) return []
  return deployment.children.map((group: any) => ({
    name: group.name,
    expanded: true,
    children: group.children.map((child: any) => ({
      name: child.name,
      x: child.x,
      y: child.y
    }))
  }))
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
```

- [ ] **步骤 2：Commit**

```bash
git add evaluation-ui/src/views/Evaluation.vue
git commit -m "feat: add evaluation page main component"
```

---

## 任务 9：集成测试

- [ ] **步骤 1：启动后端**

```bash
cd d:/project/ai/vs/test/log-collector
./mvnw spring-boot:run
```

- [ ] **步骤 2：启动前端**

```bash
cd d:/project/ai/vs/test/evaluation-ui
npm run dev
```

- [ ] **步骤 3：验证功能**

1. 打开 http://localhost:5173/evaluation
2. 确认实例下拉框显示
3. 确认连接状态显示"已连接"
4. 确认弹药卡片显示红蓝方统计
5. 确认装备树显示
6. 确认轨迹图显示
7. 点击弹药卡片确认详情弹窗弹出

- [ ] **步骤 4：Final Commit**

```bash
git add -A
git commit -m "feat: complete real-time evaluation dashboard"
```

---

## 完成

计划已完成并保存到 `docs/superpowers/plans/2026-06-23-realtime-evaluation.md`

两种执行方式：

**1. 子代理驱动（推荐）** - 每个任务调度一个新的子代理，任务间进行审查，快速迭代

**2. 内联执行** - 在当前会话中使用 executing-plans 执行任务，批量执行并设有检查点

选哪种方式？

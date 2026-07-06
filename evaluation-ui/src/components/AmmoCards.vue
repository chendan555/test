<template>
  <div class="ammo-cards">
    <div class="cards-header">
      <span class="side-dot" :style="{ background: side === 'red' ? '#ff4d4f' : '#1890ff' }"></span>
      <span class="side-title">{{ side === 'red' ? '红方' : '蓝方' }}弹药统计</span>
    </div>

    <!-- 图表区域 -->
    <div class="charts-row">
      <!-- 柱状图 -->
      <div class="chart-box">
        <div class="chart-label">发射 vs 命中</div>
        <v-chart class="chart" :option="barChartOption" autoresize />
      </div>
      <!-- 折线图 -->
      <div class="chart-box">
        <div class="chart-label">命中率趋势</div>
        <v-chart class="chart" :option="lineChartOption" autoresize />
      </div>
    </div>

    <!-- 数据卡片 -->
    <div class="cards-scroll">
      <div
        v-for="ammo in ammoTypes"
        :key="ammo.type"
        class="ammo-card"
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
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import VChart from 'vue-echarts'
import { use } from 'echarts/core'
import { BarChart, LineChart } from 'echarts/charts'
import { GridComponent, TooltipComponent, LegendComponent } from 'echarts/components'
import { CanvasRenderer } from 'echarts/renderers'

use([BarChart, LineChart, GridComponent, TooltipComponent, LegendComponent, CanvasRenderer])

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

const mainColor = computed(() => props.side === 'red' ? '#ff4d4f' : '#1890ff')
const lightColor = computed(() => props.side === 'red' ? '#ffccc7' : '#bae7ff')

// 柱状图配置
const barChartOption = computed(() => ({
  tooltip: { trigger: 'axis' },
  legend: { data: ['发射', '命中'], bottom: 0, textStyle: { fontSize: 11 } },
  grid: { left: 40, right: 10, top: 10, bottom: 30 },
  xAxis: {
    type: 'category',
    data: props.ammoTypes.map(a => a.type),
    axisLabel: { fontSize: 11 }
  },
  yAxis: {
    type: 'value',
    axisLabel: { fontSize: 11 }
  },
  series: [
    {
      name: '发射',
      type: 'bar',
      data: props.ammoTypes.map(a => a.fire),
      itemStyle: { color: lightColor.value }
    },
    {
      name: '命中',
      type: 'bar',
      data: props.ammoTypes.map(a => a.hit),
      itemStyle: { color: mainColor.value }
    }
  ]
}))

// 折线图配置
const lineChartOption = computed(() => ({
  tooltip: { trigger: 'axis', formatter: '{b}: {c}%' },
  grid: { left: 40, right: 10, top: 10, bottom: 20 },
  xAxis: {
    type: 'category',
    data: props.ammoTypes.map(a => a.type),
    axisLabel: { fontSize: 11 }
  },
  yAxis: {
    type: 'value',
    min: 0,
    max: 100,
    axisLabel: { fontSize: 11, formatter: '{value}%' }
  },
  series: [
    {
      type: 'line',
      data: props.ammoTypes.map(a => a.hitRate),
      smooth: true,
      symbol: 'circle',
      symbolSize: 8,
      lineStyle: { color: mainColor.value, width: 2 },
      itemStyle: { color: mainColor.value },
      areaStyle: {
        color: {
          type: 'linear',
          x: 0, y: 0, x2: 0, y2: 1,
          colorStops: [
            { offset: 0, color: mainColor.value },
            { offset: 1, color: 'rgba(255,255,255,0)' }
          ]
        }
      }
    }
  ]
}))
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
.charts-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin-bottom: 14px;
}
.chart-box {
  background: #fafafa;
  border-radius: 4px;
  padding: 8px;
}
.chart-label {
  font-size: 11px;
  color: #999;
  margin-bottom: 4px;
}
.chart {
  height: 120px;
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

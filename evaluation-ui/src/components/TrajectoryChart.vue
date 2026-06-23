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

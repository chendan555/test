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

<!-- evaluation-ui/src/components/EquipTree.vue -->
<template>
  <div class="equip-tree">
    <div class="tree-header">
      <span class="side-dot" :style="{ background: side === 'red' ? '#ff4d4f' : '#1890ff' }"></span>
      <span class="side-title">{{ side === 'red' ? '红方' : '蓝方' }}部署</span>
      <span class="toggle-all" @click="toggleAll">
        {{ allExpanded ? '全部收缩' : '全部展开' }}
      </span>
    </div>
    <div class="tree-content">
      <div v-for="(group, index) in localTree" :key="index" class="tree-group">
        <div class="group-header" @click="toggleGroup(index)">
          <span class="expand-icon">{{ group.expanded ? '▼' : '▶' }}</span>
          <span class="group-name">{{ group.name }}</span>
          <span class="group-count">({{ group.children?.length || 0 }})</span>
        </div>
        <div v-show="group.expanded" class="group-children">
          <div
            v-for="(child, ci) in group.children"
            :key="ci"
            class="tree-item"
          >
            <span class="item-prefix">{{ ci === (group.children?.length || 0) - 1 ? '└─' : '├─' }}</span>
            <span class="item-name" :style="{ color: side === 'red' ? '#ff4d4f' : '#1890ff' }">{{ child.name }}</span>
            <span v-if="child.x" class="item-pos">({{ child.x }}, {{ child.y }}, {{ child.z || 0 }})</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch, computed } from 'vue'

interface TreeNode {
  name: string
  x?: number
  y?: number
  z?: number
}

interface TreeGroup {
  name: string
  expanded: boolean
  children: TreeNode[]
}

const props = defineProps<{
  side: 'red' | 'blue'
  tree: TreeGroup[]
}>()

// 使用本地状态副本
const localTree = ref<TreeGroup[]>([])

// 监听 props 变化，同步到本地状态
watch(() => props.tree, (newTree) => {
  localTree.value = newTree.map(group => ({
    ...group,
    expanded: group.expanded ?? true
  }))
}, { immediate: true, deep: true })

const allExpanded = computed(() => {
  return localTree.value.length > 0 && localTree.value.every(group => group.expanded)
})

const toggleGroup = (index: number) => {
  localTree.value[index].expanded = !localTree.value[index].expanded
}

const toggleAll = () => {
  const newState = !allExpanded.value
  localTree.value.forEach(group => {
    group.expanded = newState
  })
}
</script>

<style scoped>
.equip-tree {
  border: 1px solid #eee;
  border-radius: 6px;
  padding: 16px;
  display: flex;
  flex-direction: column;
}
.tree-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 12px;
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
.toggle-all {
  margin-left: auto;
  font-size: 12px;
  color: #1890ff;
  cursor: pointer;
}
.toggle-all:hover {
  text-decoration: underline;
}
.tree-content {
  font-family: monospace;
  font-size: 13px;
  color: #666;
  line-height: 1.8;
  flex: 1;
  max-height: 300px;
  overflow-y: auto;
  padding-right: 8px;
}

/* 自定义滚动条 */
.tree-content::-webkit-scrollbar {
  width: 6px;
}
.tree-content::-webkit-scrollbar-track {
  background: #f1f1f1;
  border-radius: 3px;
}
.tree-content::-webkit-scrollbar-thumb {
  background: #ccc;
  border-radius: 3px;
}
.tree-content::-webkit-scrollbar-thumb:hover {
  background: #999;
}

.group-header {
  cursor: pointer;
  padding: 4px 0;
  user-select: none;
}
.group-header:hover {
  background: #f5f5f5;
}
.expand-icon {
  color: #999;
  font-size: 12px;
}
.group-name {
  font-weight: 500;
  color: #333;
}
.group-count {
  color: #999;
  font-size: 12px;
  font-weight: normal;
}
.group-children {
  padding-left: 20px;
}
.tree-item {
  white-space: nowrap;
  padding: 2px 0;
}
.tree-item:hover {
  background: #f5f5f5;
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

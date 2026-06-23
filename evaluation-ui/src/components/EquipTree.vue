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

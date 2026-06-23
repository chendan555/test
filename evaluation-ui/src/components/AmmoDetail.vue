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

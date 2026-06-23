import { ref, onUnmounted } from 'vue'

export interface WebSocketMessage<T = unknown> {
  type: string
  data: T
}

const MAX_RETRIES = 5
const BASE_DELAY_MS = 1000

export function useWebSocket<T = unknown>(url: string) {
  const isConnected = ref(false)
  const lastMessage = ref<WebSocketMessage<T> | null>(null)
  let ws: WebSocket | null = null
  let currentInstanceId: string | null = null
  let retryCount = 0
  let retryTimer: ReturnType<typeof setTimeout> | null = null

  const connect = (instanceId: string) => {
    // 先断开旧连接并取消待执行的重连
    cleanup()
    currentInstanceId = instanceId
    retryCount = 0
    doConnect(instanceId)
  }

  const doConnect = (instanceId: string) => {
    ws = new WebSocket(url)

    ws.onopen = () => {
      isConnected.value = true
      retryCount = 0 // 连接成功，重置重试计数
      ws?.send(JSON.stringify({ action: 'subscribe', instanceId }))
    }

    ws.onmessage = (event) => {
      lastMessage.value = JSON.parse(event.data)
    }

    ws.onclose = () => {
      isConnected.value = false
      scheduleReconnect(instanceId)
    }

    ws.onerror = (error) => {
      console.error('WebSocket error:', error)
      isConnected.value = false
      // onclose 会紧随 onerror 触发，由 onclose 负责重连
    }
  }

  /** 指数退避重连：延迟 = BASE_DELAY_MS * 2^retryCount，最多 MAX_RETRIES 次 */
  const scheduleReconnect = (instanceId: string) => {
    if (retryCount >= MAX_RETRIES) {
      console.warn(`WebSocket 已达最大重连次数 (${MAX_RETRIES})，停止重连`)
      return
    }
    const delay = BASE_DELAY_MS * Math.pow(2, retryCount)
    retryCount++
    console.log(`WebSocket 将在 ${delay}ms 后尝试第 ${retryCount} 次重连...`)
    retryTimer = setTimeout(() => doConnect(instanceId), delay)
  }

  const cleanup = () => {
    if (retryTimer) {
      clearTimeout(retryTimer)
      retryTimer = null
    }
    if (ws) {
      // 移除事件监听，防止旧 socket 触发重连
      ws.onclose = null
      ws.onerror = null
      ws.close()
      ws = null
    }
  }

  /** 向服务器发送 unsubscribe，取消当前实例的订阅（不断开连接） */
  const unsubscribe = () => {
    if (ws && currentInstanceId && isConnected.value) {
      ws.send(JSON.stringify({ action: 'unsubscribe', instanceId: currentInstanceId }))
    }
  }

  const disconnect = () => {
    // 主动断开：不重连，清除重试计数
    retryCount = MAX_RETRIES // 阻止自动重连
    cleanup()
    isConnected.value = false
  }

  onUnmounted(() => {
    disconnect()
  })

  return { isConnected, lastMessage, connect, disconnect, unsubscribe }
}

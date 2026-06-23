import { ref, onUnmounted } from 'vue'

export interface WebSocketMessage<T = unknown> {
  type: string
  data: T
}

export function useWebSocket<T = unknown>(url: string) {
  const isConnected = ref(false)
  const lastMessage = ref<WebSocketMessage<T> | null>(null)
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

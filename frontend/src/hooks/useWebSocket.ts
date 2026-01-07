import { useEffect, useCallback, useRef } from 'react'
import { wsClient } from '@/services/websocket'
import { useUIStore } from '@/stores'

export function useWebSocket() {
  const { setConnected, setReconnecting } = useUIStore()
  const unsubscribeRef = useRef<(() => void) | null>(null)

  const connect = useCallback(() => {
    // Subscribe to status changes
    unsubscribeRef.current = wsClient.onStatusChange((status) => {
      switch (status) {
        case 'connected':
          setConnected(true)
          setReconnecting(false)
          break
        case 'disconnected':
          setConnected(false)
          setReconnecting(false)
          break
        case 'reconnecting':
          setConnected(false)
          setReconnecting(true)
          break
        case 'connecting':
          setReconnecting(true)
          break
      }
    })

    // Connect to WebSocket
    wsClient.connect()
  }, [setConnected, setReconnecting])

  const disconnect = useCallback(() => {
    if (unsubscribeRef.current) {
      unsubscribeRef.current()
      unsubscribeRef.current = null
    }
    wsClient.disconnect()
  }, [])

  // Cleanup on unmount
  useEffect(() => {
    return () => {
      if (unsubscribeRef.current) {
        unsubscribeRef.current()
      }
    }
  }, [])

  return {
    connect,
    disconnect,
    isConnected: wsClient.isConnected(),
    getStatus: wsClient.getStatus.bind(wsClient),
  }
}

export default useWebSocket

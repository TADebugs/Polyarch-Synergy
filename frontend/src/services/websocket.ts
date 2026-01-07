import type { Mode } from '@/types/chat'
import type { CouncilResponse, CouncilRound } from '@/types/council'
import type { OptimizerResponse, RoutingPlan, SubtaskResult } from '@/types/optimizer'

type WebSocketStatus = 'connecting' | 'connected' | 'disconnected' | 'reconnecting'

// Backend WebSocket event types
export type WSEventType =
  | 'start'
  | 'round'           // Council: round completed
  | 'routing_plan'    // Optimizer: plan ready
  | 'subtask_result'  // Optimizer: subtask done
  | 'complete'
  | 'error'

export interface WSMessage {
  type: WSEventType
  data?: unknown
  error?: string
}

// Council-specific events
export interface CouncilStartEvent {
  type: 'start'
  data: { question: string; max_rounds: number }
}

export interface CouncilRoundEvent {
  type: 'round'
  data: CouncilRound
}

export interface CouncilCompleteEvent {
  type: 'complete'
  data: CouncilResponse
}

// Optimizer-specific events
export interface OptimizerStartEvent {
  type: 'start'
  data: { task: string }
}

export interface OptimizerRoutingPlanEvent {
  type: 'routing_plan'
  data: RoutingPlan
}

export interface OptimizerSubtaskResultEvent {
  type: 'subtask_result'
  data: SubtaskResult
}

export interface OptimizerCompleteEvent {
  type: 'complete'
  data: OptimizerResponse
}

export interface ErrorEvent {
  type: 'error'
  error: string
}

// Handler types
type StatusHandler = (status: WebSocketStatus) => void
type MessageHandler = (message: WSMessage) => void

interface CouncilHandlers {
  onStart?: (data: CouncilStartEvent['data']) => void
  onRound?: (data: CouncilRound) => void
  onComplete?: (data: CouncilResponse) => void
  onError?: (error: string) => void
}

interface OptimizerHandlers {
  onStart?: (data: OptimizerStartEvent['data']) => void
  onRoutingPlan?: (data: RoutingPlan) => void
  onSubtaskResult?: (data: SubtaskResult) => void
  onComplete?: (data: OptimizerResponse) => void
  onError?: (error: string) => void
}

interface WebSocketConfig {
  baseUrl: string
  reconnect: boolean
  maxReconnectAttempts: number
  reconnectBaseDelay: number
  reconnectMaxDelay: number
}

const DEFAULT_CONFIG: WebSocketConfig = {
  baseUrl: import.meta.env.VITE_WS_URL || import.meta.env.VITE_API_URL?.replace('http', 'ws') || 'ws://localhost:8000',
  reconnect: true,
  maxReconnectAttempts: 5,
  reconnectBaseDelay: 1000,
  reconnectMaxDelay: 30000,
}

class WebSocketClient {
  private ws: WebSocket | null = null
  private config: WebSocketConfig
  private status: WebSocketStatus = 'disconnected'
  private reconnectAttempts = 0
  private reconnectTimeout: ReturnType<typeof setTimeout> | null = null
  private clientId: string

  private statusHandlers: Set<StatusHandler> = new Set()
  private messageHandlers: Set<MessageHandler> = new Set()
  private councilHandlers: CouncilHandlers | null = null
  private optimizerHandlers: OptimizerHandlers | null = null
  private currentMode: Mode | null = null

  constructor(config: Partial<WebSocketConfig> = {}) {
    this.config = { ...DEFAULT_CONFIG, ...config }
    this.clientId = crypto.randomUUID()
  }

  // Connection management
  connect(): void {
    if (this.ws?.readyState === WebSocket.OPEN) {
      return
    }

    this.setStatus('connecting')

    try {
      const url = `${this.config.baseUrl}/api/v1/ws/stream/${this.clientId}`
      console.log(`[WebSocket] Connecting to ${url}`)
      this.ws = new WebSocket(url)

      this.ws.onopen = this.handleOpen.bind(this)
      this.ws.onclose = this.handleClose.bind(this)
      this.ws.onerror = this.handleError.bind(this)
      this.ws.onmessage = this.handleMessage.bind(this)
    } catch (error) {
      console.error('[WebSocket] Failed to create connection:', error)
      this.handleReconnect()
    }
  }

  disconnect(): void {
    this.config.reconnect = false
    this.cleanup()
    this.setStatus('disconnected')
  }

  private cleanup(): void {
    if (this.reconnectTimeout) {
      clearTimeout(this.reconnectTimeout)
      this.reconnectTimeout = null
    }

    if (this.ws) {
      this.ws.onopen = null
      this.ws.onclose = null
      this.ws.onerror = null
      this.ws.onmessage = null
      this.ws.close()
      this.ws = null
    }

    this.councilHandlers = null
    this.optimizerHandlers = null
    this.currentMode = null
  }

  // Event handlers
  private handleOpen(): void {
    console.log('[WebSocket] Connected')
    this.setStatus('connected')
    this.reconnectAttempts = 0
  }

  private handleClose(event: CloseEvent): void {
    console.log('[WebSocket] Disconnected:', event.code, event.reason)
    this.cleanup()

    if (this.config.reconnect && this.reconnectAttempts < this.config.maxReconnectAttempts) {
      this.handleReconnect()
    } else {
      this.setStatus('disconnected')
    }
  }

  private handleError(event: Event): void {
    console.error('[WebSocket] Error:', event)
  }

  private handleMessage(event: MessageEvent): void {
    try {
      const message: WSMessage = JSON.parse(event.data)
      console.log('[WebSocket] Received:', message.type)

      // Notify generic handlers
      this.messageHandlers.forEach((handler) => handler(message))

      // Handle mode-specific events
      if (this.currentMode === 'council' && this.councilHandlers) {
        this.handleCouncilMessage(message)
      } else if (this.currentMode === 'optimizer' && this.optimizerHandlers) {
        this.handleOptimizerMessage(message)
      }
    } catch (error) {
      console.error('[WebSocket] Failed to parse message:', error)
    }
  }

  private handleCouncilMessage(message: WSMessage): void {
    if (!this.councilHandlers) return

    switch (message.type) {
      case 'start':
        this.councilHandlers.onStart?.(message.data as CouncilStartEvent['data'])
        break
      case 'round':
        this.councilHandlers.onRound?.(message.data as CouncilRound)
        break
      case 'complete':
        this.councilHandlers.onComplete?.(message.data as CouncilResponse)
        this.councilHandlers = null
        this.currentMode = null
        break
      case 'error':
        this.councilHandlers.onError?.(message.error || 'Unknown error')
        this.councilHandlers = null
        this.currentMode = null
        break
    }
  }

  private handleOptimizerMessage(message: WSMessage): void {
    if (!this.optimizerHandlers) return

    switch (message.type) {
      case 'start':
        this.optimizerHandlers.onStart?.(message.data as OptimizerStartEvent['data'])
        break
      case 'routing_plan':
        this.optimizerHandlers.onRoutingPlan?.(message.data as RoutingPlan)
        break
      case 'subtask_result':
        this.optimizerHandlers.onSubtaskResult?.(message.data as SubtaskResult)
        break
      case 'complete':
        this.optimizerHandlers.onComplete?.(message.data as OptimizerResponse)
        this.optimizerHandlers = null
        this.currentMode = null
        break
      case 'error':
        this.optimizerHandlers.onError?.(message.error || 'Unknown error')
        this.optimizerHandlers = null
        this.currentMode = null
        break
    }
  }

  // Reconnection
  private handleReconnect(): void {
    this.reconnectAttempts++
    this.setStatus('reconnecting')

    const delay = Math.min(
      this.config.reconnectBaseDelay * Math.pow(2, this.reconnectAttempts - 1),
      this.config.reconnectMaxDelay
    )

    console.log(
      `[WebSocket] Reconnecting in ${delay}ms (attempt ${this.reconnectAttempts}/${this.config.maxReconnectAttempts})`
    )

    this.reconnectTimeout = setTimeout(() => {
      this.connect()
    }, delay)
  }

  // Public methods
  send(message: object): void {
    if (this.ws?.readyState === WebSocket.OPEN) {
      this.ws.send(JSON.stringify(message))
    } else {
      console.warn('[WebSocket] Cannot send - not connected')
    }
  }

  // Start council deliberation via WebSocket
  startCouncil(
    question: string,
    conversationId: string | null,
    handlers: CouncilHandlers
  ): void {
    this.currentMode = 'council'
    this.councilHandlers = handlers

    this.send({
      mode: 'council',
      content: question,
      conversation_id: conversationId,
    })
  }

  // Start optimizer task via WebSocket
  startOptimizer(
    task: string,
    conversationId: string | null,
    handlers: OptimizerHandlers
  ): void {
    this.currentMode = 'optimizer'
    this.optimizerHandlers = handlers

    this.send({
      mode: 'optimizer',
      content: task,
      conversation_id: conversationId,
    })
  }

  // Cancel current operation
  cancel(): void {
    this.councilHandlers = null
    this.optimizerHandlers = null
    this.currentMode = null
  }

  // Status management
  private setStatus(status: WebSocketStatus): void {
    this.status = status
    this.statusHandlers.forEach((handler) => handler(status))
  }

  getStatus(): WebSocketStatus {
    return this.status
  }

  isConnected(): boolean {
    return this.status === 'connected'
  }

  // Subscription methods
  onMessage(handler: MessageHandler): () => void {
    this.messageHandlers.add(handler)
    return () => this.messageHandlers.delete(handler)
  }

  onStatusChange(handler: StatusHandler): () => void {
    this.statusHandlers.add(handler)
    return () => this.statusHandlers.delete(handler)
  }
}

// Singleton instance
export const wsClient = new WebSocketClient()

export { WebSocketClient }
export default wsClient

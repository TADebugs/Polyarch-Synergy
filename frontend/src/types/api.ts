// Generic API response wrapper
export interface ApiResponse<T> {
  data: T
  message?: string
  success: boolean
}

// Error response
export interface ApiError {
  message: string
  code?: string
  status: number
  details?: Record<string, unknown>
}

// Pagination
export interface PaginationParams {
  page?: number
  limit?: number
  offset?: number
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  limit: number
  hasMore: boolean
}

// Health check
export interface HealthCheckResponse {
  status: 'healthy' | 'degraded' | 'unhealthy'
  version: string
  timestamp: string
  services: {
    database: boolean
    redis?: boolean
    ai_clients: Record<string, boolean>
  }
}

// WebSocket message types
export type WebSocketMessageType =
  | 'connect'
  | 'disconnect'
  | 'stream_start'
  | 'stream_chunk'
  | 'stream_end'
  | 'error'
  | 'ping'
  | 'pong'

export interface WebSocketMessage {
  type: WebSocketMessageType
  payload?: unknown
  timestamp: string
  requestId?: string
}

export interface StreamStartPayload {
  conversationId: string
  messageId: string
  mode: 'council' | 'optimizer'
}

export interface StreamChunkPayload {
  content: string
  isComplete: boolean
}

export interface StreamEndPayload {
  conversationId: string
  messageId: string
  metadata?: {
    councilDecisionId?: string
    taskRoutingId?: string
    tokenCount?: number
    responseTimeMs?: number
  }
}

export interface ErrorPayload {
  message: string
  code?: string
  retryable: boolean
}

// Request retry configuration
export interface RetryConfig {
  maxRetries: number
  baseDelay: number
  maxDelay: number
  retryableStatuses: number[]
}

// Request timeout configuration
export interface TimeoutConfig {
  default: number
  aiRequest: number
  upload: number
}

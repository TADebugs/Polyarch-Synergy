import axios, { AxiosError, AxiosInstance, AxiosRequestConfig } from 'axios'
import type {
  Conversation,
  ConversationListItem,
  ConversationCreate,
  ConversationUpdate,
  Message,
  Mode,
} from '@/types/chat'
import type {
  CouncilRequest,
  CouncilResponse,
  CouncilDecisionRecord,
  CouncilHistory,
} from '@/types/council'
import type {
  OptimizerRequest,
  OptimizerResponse,
  TaskRoutingLog,
  OptimizerAnalytics,
} from '@/types/optimizer'

// Configuration
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const RETRY_CONFIG = {
  maxRetries: 3,
  baseDelay: 1000,
  maxDelay: 10000,
  retryableStatuses: [408, 429, 500, 502, 503, 504],
}

const TIMEOUT_CONFIG = {
  default: 30000, // 30 seconds
  aiRequest: 180000, // 3 minutes for AI calls
}

// Error type
export interface ApiError {
  message: string
  code?: string
  status: number
  details?: Record<string, unknown>
}

// Create axios instance
const createApiClient = (): AxiosInstance => {
  const client = axios.create({
    baseURL: API_BASE_URL,
    timeout: TIMEOUT_CONFIG.default,
    headers: {
      'Content-Type': 'application/json',
    },
  })

  // Request interceptor
  client.interceptors.request.use(
    (config) => {
      config.metadata = { startTime: Date.now() }
      if (import.meta.env.DEV) {
        console.log(`[API] ${config.method?.toUpperCase()} ${config.url}`)
      }
      return config
    },
    (error) => Promise.reject(error)
  )

  // Response interceptor
  client.interceptors.response.use(
    (response) => {
      if (import.meta.env.DEV) {
        const duration = Date.now() - (response.config.metadata?.startTime || 0)
        console.log(`[API] ${response.config.url} completed in ${duration}ms`)
      }
      return response
    },
    async (error: AxiosError) => {
      const config = error.config as AxiosRequestConfig & {
        _retryCount?: number
        metadata?: { startTime: number }
      }

      if (!config) {
        return Promise.reject(normalizeError(error))
      }

      config._retryCount = config._retryCount || 0

      const shouldRetry =
        config._retryCount < RETRY_CONFIG.maxRetries &&
        error.response &&
        RETRY_CONFIG.retryableStatuses.includes(error.response.status)

      if (shouldRetry) {
        config._retryCount++
        let delay = RETRY_CONFIG.baseDelay * Math.pow(2, config._retryCount - 1)

        if (error.response?.status === 429) {
          const retryAfter = error.response.headers['retry-after']
          if (retryAfter) {
            delay = parseInt(retryAfter, 10) * 1000
          }
        }

        delay = Math.min(delay, RETRY_CONFIG.maxDelay)
        console.log(`[API] Retrying (${config._retryCount}/${RETRY_CONFIG.maxRetries}) after ${delay}ms`)

        await sleep(delay)
        return client(config)
      }

      return Promise.reject(normalizeError(error))
    }
  )

  return client
}

const sleep = (ms: number) => new Promise((resolve) => setTimeout(resolve, ms))

const normalizeError = (error: AxiosError): ApiError => {
  if (error.response) {
    const data = error.response.data as Record<string, unknown>
    return {
      message: (data?.message as string) || (data?.detail as string) || 'An error occurred',
      code: data?.code as string,
      status: error.response.status,
      details: data,
    }
  }

  if (error.code === 'ECONNABORTED') {
    return { message: 'Request timed out. Please try again.', code: 'TIMEOUT', status: 408 }
  }

  if (!error.response) {
    return { message: 'Network error. Please check your connection.', code: 'NETWORK_ERROR', status: 0 }
  }

  return { message: error.message || 'An unexpected error occurred', code: 'UNKNOWN', status: 500 }
}

// API clients
const apiClient = createApiClient()
const aiApiClient = createApiClient()
aiApiClient.defaults.timeout = TIMEOUT_CONFIG.aiRequest

// Declare module augmentation
declare module 'axios' {
  export interface AxiosRequestConfig {
    metadata?: { startTime: number }
    _retryCount?: number
  }
}

// ============================================================================
// Health & Info
// ============================================================================

export interface HealthResponse {
  status: string
  version: string
  database: string
}

export interface AvailableModel {
  id: string
  provider: string
  name: string
}

export const checkHealth = async (): Promise<HealthResponse> => {
  const response = await apiClient.get<HealthResponse>('/health')
  return response.data
}

export const getAvailableModels = async (): Promise<AvailableModel[]> => {
  const response = await apiClient.get<{ models: AvailableModel[] }>('/api/v1/models')
  return response.data.models
}

// ============================================================================
// Conversations
// ============================================================================

export const createConversation = async (data: ConversationCreate): Promise<Conversation> => {
  const response = await apiClient.post<Conversation>('/api/v1/chat/conversations', data)
  return response.data
}

export const getConversations = async (
  skip = 0,
  limit = 50
): Promise<ConversationListItem[]> => {
  const response = await apiClient.get<{ conversations: ConversationListItem[]; total: number }>(
    '/api/v1/chat/conversations',
    {
      params: { skip, limit },
    }
  )
  return response.data.conversations
}

export const getConversation = async (id: string): Promise<Conversation> => {
  const response = await apiClient.get<Conversation>(`/api/v1/chat/conversations/${id}`)
  return response.data
}

export const updateConversation = async (
  id: string,
  data: ConversationUpdate
): Promise<Conversation> => {
  const response = await apiClient.patch<Conversation>(`/api/v1/chat/conversations/${id}`, data)
  return response.data
}

export const deleteConversation = async (id: string): Promise<void> => {
  await apiClient.delete(`/api/v1/chat/conversations/${id}`)
}

export const getConversationMessages = async (
  conversationId: string,
  skip = 0,
  limit = 100
): Promise<Message[]> => {
  const response = await apiClient.get<{ messages: Message[]; total: number }>(
    `/api/v1/chat/conversations/${conversationId}/messages`,
    { params: { skip, limit } }
  )
  return response.data.messages
}

// ============================================================================
// Council Mode
// ============================================================================

export const executeCouncil = async (request: CouncilRequest): Promise<CouncilResponse> => {
  const response = await aiApiClient.post<CouncilResponse>('/api/v1/council/execute', request)
  return response.data
}

export const getCouncilDecision = async (decisionId: string): Promise<CouncilDecisionRecord> => {
  const response = await apiClient.get<CouncilDecisionRecord>(`/api/v1/council/decision/${decisionId}`)
  return response.data
}

export const getCouncilHistory = async (conversationId: string): Promise<CouncilHistory> => {
  const response = await apiClient.get<CouncilHistory>(`/api/v1/council/history/${conversationId}`)
  return response.data
}

// ============================================================================
// Optimizer Mode
// ============================================================================

export const executeOptimizer = async (request: OptimizerRequest): Promise<OptimizerResponse> => {
  const response = await aiApiClient.post<OptimizerResponse>('/api/v1/optimizer/execute', request)
  return response.data
}

export const getTaskRouting = async (routingId: string): Promise<TaskRoutingLog> => {
  const response = await apiClient.get<TaskRoutingLog>(`/api/v1/optimizer/routing/${routingId}`)
  return response.data
}

export const getOptimizerAnalytics = async (): Promise<OptimizerAnalytics> => {
  const response = await apiClient.get<OptimizerAnalytics>('/api/v1/optimizer/analytics')
  return response.data
}

// Export clients
export { apiClient, aiApiClient }

// Default export
export default {
  checkHealth,
  getAvailableModels,
  createConversation,
  getConversations,
  getConversation,
  updateConversation,
  deleteConversation,
  getConversationMessages,
  executeCouncil,
  getCouncilDecision,
  getCouncilHistory,
  executeOptimizer,
  getTaskRouting,
  getOptimizerAnalytics,
}

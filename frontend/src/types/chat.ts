export type Mode = 'council' | 'optimizer'

export type MessageRole = 'user' | 'assistant'

export interface Message {
  id: string
  conversation_id: string
  role: MessageRole
  content: string
  metadata_?: Record<string, unknown>
  created_at: string
}

export interface Conversation {
  id: string
  user_id?: string
  mode: Mode
  title?: string
  created_at: string
  updated_at: string
  messages?: Message[]
}

export interface ConversationListItem {
  id: string
  title?: string
  mode: Mode
  created_at: string
  updated_at: string
}

// Request/Response types matching backend schemas
export interface ConversationCreate {
  mode: Mode
  title?: string
}

export interface ConversationUpdate {
  title: string
}

export interface MessageCreate {
  content: string
}

export interface StreamChunk {
  type: 'content' | 'done' | 'error' | 'metadata'
  content?: string
  metadata?: Record<string, unknown>
  error?: string
}

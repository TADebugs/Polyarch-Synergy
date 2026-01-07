import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import type { Message, Conversation, ConversationListItem, Mode } from '@/types'
import { generateId } from '@/lib/utils'

interface ChatState {
  // Current conversation
  currentConversationId: string | null
  messages: Message[]
  isStreaming: boolean
  streamingContent: string

  // Conversation list
  conversations: ConversationListItem[]

  // Input
  inputValue: string

  // Actions
  setCurrentConversation: (id: string | null) => void
  setMessages: (messages: Message[]) => void
  addMessage: (message: Message) => void
  updateMessage: (id: string, updates: Partial<Message>) => void
  deleteMessage: (id: string) => void

  setIsStreaming: (isStreaming: boolean) => void
  setStreamingContent: (content: string) => void
  appendStreamingContent: (chunk: string) => void

  setConversations: (conversations: ConversationListItem[]) => void
  addConversation: (conversation: ConversationListItem) => void
  updateConversation: (id: string, updates: Partial<ConversationListItem>) => void
  deleteConversation: (id: string) => void

  setInputValue: (value: string) => void

  // Helpers
  createNewConversation: (mode: Mode) => string
  clearCurrentConversation: () => void
  reset: () => void
}

const initialState = {
  currentConversationId: null,
  messages: [],
  isStreaming: false,
  streamingContent: '',
  conversations: [],
  inputValue: '',
}

export const useChatStore = create<ChatState>()(
  persist(
    (set, get) => ({
      ...initialState,

      setCurrentConversation: (id) => set({ currentConversationId: id }),

      setMessages: (messages) => set({ messages }),

      addMessage: (message) =>
        set((state) => ({
          messages: [...state.messages, message],
        })),

      updateMessage: (id, updates) =>
        set((state) => ({
          messages: state.messages.map((msg) =>
            msg.id === id ? { ...msg, ...updates } : msg
          ),
        })),

      deleteMessage: (id) =>
        set((state) => ({
          messages: state.messages.filter((msg) => msg.id !== id),
        })),

      setIsStreaming: (isStreaming) => set({ isStreaming }),

      setStreamingContent: (content) => set({ streamingContent: content }),

      appendStreamingContent: (chunk) =>
        set((state) => ({
          streamingContent: state.streamingContent + chunk,
        })),

      setConversations: (conversations) => set({ conversations }),

      addConversation: (conversation) =>
        set((state) => ({
          conversations: [conversation, ...state.conversations],
        })),

      updateConversation: (id, updates) =>
        set((state) => ({
          conversations: state.conversations.map((conv) =>
            conv.id === id ? { ...conv, ...updates } : conv
          ),
        })),

      deleteConversation: (id) =>
        set((state) => ({
          conversations: state.conversations.filter((conv) => conv.id !== id),
          currentConversationId:
            state.currentConversationId === id ? null : state.currentConversationId,
          messages: state.currentConversationId === id ? [] : state.messages,
        })),

      setInputValue: (value) => set({ inputValue: value }),

      createNewConversation: (mode) => {
        const id = generateId()
        const now = new Date().toISOString()
        const conversation: ConversationListItem = {
          id,
          mode,
          created_at: now,
          updated_at: now,
        }
        get().addConversation(conversation)
        get().setCurrentConversation(id)
        get().setMessages([])
        return id
      },

      clearCurrentConversation: () =>
        set({
          currentConversationId: null,
          messages: [],
          streamingContent: '',
          isStreaming: false,
        }),

      reset: () => set(initialState),
    }),
    {
      name: 'polyarch-chat-storage',
      partialize: (state) => ({
        conversations: state.conversations,
      }),
    }
  )
)

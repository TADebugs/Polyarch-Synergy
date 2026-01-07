import { useState, useCallback } from 'react'
import { useChatStore, useModeStore, useUIStore } from '@/stores'
import { useStreamingResponse } from './useStreamingResponse'
import * as api from '@/services/api'
import { generateId } from '@/lib/utils'
import type { Message } from '@/types'

export function useChat() {
  const [isLoading, setIsLoading] = useState(false)
  const { mode } = useModeStore()
  const {
    addMessage,
    setMessages,
    updateConversation,
    currentConversationId,
    addConversation,
    setCurrentConversation,
  } = useChatStore()
  const { addToast } = useUIStore()

  const { startStream, cancelStream } = useStreamingResponse({
    onError: (error: string) => {
      addToast({
        type: 'error',
        title: 'Stream error',
        description: error,
      })
    },
  })

  // Create a new conversation via the backend API
  const createConversation = useCallback(
    async (conversationMode?: 'council' | 'optimizer') => {
      const targetMode = conversationMode || mode
      try {
        const conversation = await api.createConversation({ mode: targetMode })
        addConversation({
          id: conversation.id,
          mode: conversation.mode,
          title: conversation.title,
          created_at: conversation.created_at,
          updated_at: conversation.updated_at,
        })
        setCurrentConversation(conversation.id)
        setMessages([])
        return conversation.id
      } catch (error) {
        console.error('Failed to create conversation:', error)
        addToast({
          type: 'error',
          title: 'Failed to create conversation',
        })
        throw error
      }
    },
    [mode, addConversation, setCurrentConversation, setMessages, addToast]
  )

  const sendMessage = useCallback(
    async (content: string, conversationId?: string) => {
      let convId = conversationId || currentConversationId

      // Auto-create conversation if none exists
      if (!convId) {
        convId = await createConversation()
      }

      setIsLoading(true)

      try {
        // Add user message immediately (optimistic update)
        const userMessage: Message = {
          id: generateId(),
          conversation_id: convId,
          role: 'user',
          content,
          metadata_: { mode },
          created_at: new Date().toISOString(),
        }
        addMessage(userMessage)

        // Update conversation title if this is the first message
        const conversation = useChatStore.getState().conversations.find(
          (c) => c.id === convId
        )
        if (!conversation?.title) {
          const title = content.slice(0, 50) + (content.length > 50 ? '...' : '')
          updateConversation(convId, { title })
          // Also update on backend
          try {
            await api.updateConversation(convId, { title })
          } catch {
            // Silently fail - local update is enough for now
          }
        }

        // Start streaming response via WebSocket
        startStream(convId, content, mode)
      } catch (error) {
        console.error('Failed to send message:', error)
        throw error
      } finally {
        setIsLoading(false)
      }
    },
    [currentConversationId, mode, addMessage, updateConversation, startStream, createConversation]
  )

  const loadConversation = useCallback(
    async (conversationId: string) => {
      setIsLoading(true)

      try {
        const conversation = await api.getConversation(conversationId)
        setCurrentConversation(conversationId)
        if (conversation.messages) {
          setMessages(conversation.messages)
        } else {
          // Load messages separately if not included
          const messages = await api.getConversationMessages(conversationId)
          setMessages(messages)
        }
      } catch (error) {
        console.error('Failed to load conversation:', error)
        // If conversation not found, just clear messages
        setMessages([])
      } finally {
        setIsLoading(false)
      }
    },
    [setMessages, setCurrentConversation]
  )

  // Load all conversations from the backend
  const loadConversations = useCallback(async () => {
    try {
      const conversations = await api.getConversations()
      useChatStore.getState().setConversations(conversations)
    } catch (error) {
      console.error('Failed to load conversations:', error)
    }
  }, [])

  const deleteConversation = useCallback(
    async (conversationId: string) => {
      try {
        await api.deleteConversation(conversationId)
        useChatStore.getState().deleteConversation(conversationId)
        addToast({
          type: 'success',
          title: 'Conversation deleted',
        })
      } catch (error) {
        console.error('Failed to delete conversation:', error)
        addToast({
          type: 'error',
          title: 'Failed to delete conversation',
        })
      }
    },
    [addToast]
  )

  return {
    sendMessage,
    cancelStream,
    createConversation,
    loadConversation,
    loadConversations,
    deleteConversation,
    isLoading,
  }
}

export default useChat

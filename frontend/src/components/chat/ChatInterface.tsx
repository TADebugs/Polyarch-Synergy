import { useEffect, useCallback } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { MessageList } from './MessageList'
import { MessageInput } from './MessageInput'
import { useChatStore, useModeStore, useUIStore } from '@/stores'
import { useChat } from '@/hooks/useChat'
import { useWebSocket } from '@/hooks/useWebSocket'

export function ChatInterface() {
  const { conversationId } = useParams()
  const navigate = useNavigate()
  const { mode } = useModeStore()
  const {
    currentConversationId,
    setCurrentConversation,
    setMessages,
  } = useChatStore()
  const { addToast } = useUIStore()

  const { sendMessage, cancelStream, loadConversation, loadConversations, createConversation, isLoading } = useChat()
  const { connect, disconnect } = useWebSocket()

  // Connect WebSocket on mount and load conversations
  useEffect(() => {
    connect()
    loadConversations() // Load conversations from backend on mount
    return () => disconnect()
  }, [connect, disconnect, loadConversations])

  // Handle conversation loading
  useEffect(() => {
    if (conversationId) {
      // Load existing conversation
      if (conversationId !== currentConversationId) {
        loadConversation(conversationId)
      }
    } else {
      // No conversation selected - clear state
      setCurrentConversation(null)
      setMessages([])
    }
  }, [conversationId, currentConversationId, setCurrentConversation, setMessages, loadConversation])

  const handleSend = useCallback(
    async (content: string) => {
      try {
        let convId = currentConversationId

        // Create new conversation if needed
        if (!convId) {
          convId = await createConversation(mode)
          navigate(`/chat/${convId}`, { replace: true })
        }

        await sendMessage(content, convId)
      } catch (error) {
        console.error('Failed to send message:', error)
        addToast({
          type: 'error',
          title: 'Failed to send message',
          description: error instanceof Error ? error.message : 'Please try again.',
        })
      }
    },
    [currentConversationId, createConversation, mode, navigate, sendMessage, addToast]
  )

  const handleCancel = useCallback(() => {
    cancelStream()
  }, [cancelStream])

  return (
    <div className="flex h-full flex-col">
      <div className="flex-1 overflow-hidden">
        <MessageList />
      </div>
      <MessageInput
        onSend={handleSend}
        onCancel={handleCancel}
        disabled={isLoading}
      />
    </div>
  )
}

export default ChatInterface

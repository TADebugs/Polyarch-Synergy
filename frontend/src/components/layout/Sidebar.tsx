import { Plus, MessageSquare, Trash2, X } from 'lucide-react'
import { useNavigate, useParams } from 'react-router-dom'
import { Button } from '@/components/ui/button'
import { ScrollArea } from '@/components/ui/scroll-area'
import { Badge } from '@/components/ui/badge'
import { useChatStore, useModeStore, useUIStore } from '@/stores'
import { useChat } from '@/hooks/useChat'
import { cn, formatDate } from '@/lib/utils'

export function Sidebar() {
  const navigate = useNavigate()
  const { conversationId } = useParams()
  const { mode } = useModeStore()
  const {
    conversations,
    clearCurrentConversation,
  } = useChatStore()
  const { isSidebarOpen, setSidebarOpen } = useUIStore()
  const { createConversation, deleteConversation: deleteConv } = useChat()

  const handleNewChat = async () => {
    try {
      const id = await createConversation(mode)
      navigate(`/chat/${id}`)
      // Close sidebar on mobile
      if (window.innerWidth < 768) {
        setSidebarOpen(false)
      }
    } catch (error) {
      console.error('Failed to create conversation:', error)
    }
  }

  const handleSelectConversation = (id: string) => {
    navigate(`/chat/${id}`)
    // Close sidebar on mobile
    if (window.innerWidth < 768) {
      setSidebarOpen(false)
    }
  }

  const handleDeleteConversation = async (
    e: React.MouseEvent,
    id: string
  ) => {
    e.stopPropagation()
    await deleteConv(id)
    if (conversationId === id) {
      clearCurrentConversation()
      navigate('/')
    }
  }

  // Group conversations by date
  const groupedConversations = conversations.reduce(
    (groups, conv) => {
      const date = new Date(conv.created_at)
      const today = new Date()
      const yesterday = new Date(today)
      yesterday.setDate(yesterday.getDate() - 1)

      let group: string
      if (date.toDateString() === today.toDateString()) {
        group = 'Today'
      } else if (date.toDateString() === yesterday.toDateString()) {
        group = 'Yesterday'
      } else {
        group = formatDate(date)
      }

      if (!groups[group]) {
        groups[group] = []
      }
      groups[group].push(conv)
      return groups
    },
    {} as Record<string, typeof conversations>
  )

  return (
    <>
      {/* Mobile overlay */}
      {isSidebarOpen && (
        <div
          className="fixed inset-0 z-30 bg-black/50 md:hidden"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      {/* Sidebar */}
      <aside
        className={cn(
          'fixed inset-y-0 left-0 z-40 flex w-72 flex-col border-r bg-background transition-transform duration-200 md:relative md:translate-x-0',
          isSidebarOpen ? 'translate-x-0' : '-translate-x-full'
        )}
      >
        {/* Header */}
        <div className="flex h-14 items-center justify-between border-b px-4">
          <span className="font-semibold">Conversations</span>
          <Button
            variant="ghost"
            size="icon"
            className="md:hidden"
            onClick={() => setSidebarOpen(false)}
          >
            <X className="h-5 w-5" />
          </Button>
        </div>

        {/* New Chat Button */}
        <div className="p-3">
          <Button
            className="w-full justify-start gap-2"
            onClick={handleNewChat}
          >
            <Plus className="h-4 w-4" />
            New Chat
          </Button>
        </div>

        {/* Conversation List */}
        <ScrollArea className="flex-1 px-3">
          {Object.entries(groupedConversations).map(([date, convs]) => (
            <div key={date} className="mb-4">
              <h3 className="mb-2 px-2 text-xs font-medium text-muted-foreground">
                {date}
              </h3>
              <div className="space-y-1">
                {convs.map((conv) => (
                  <button
                    key={conv.id}
                    className={cn(
                      'group flex w-full items-center gap-2 rounded-lg px-2 py-2 text-left text-sm transition-colors hover:bg-accent',
                      conversationId === conv.id && 'bg-accent'
                    )}
                    onClick={() => handleSelectConversation(conv.id)}
                  >
                    <MessageSquare className="h-4 w-4 shrink-0 text-muted-foreground" />
                    <div className="flex-1 overflow-hidden">
                      <p className="truncate font-medium">
                        {conv.title || 'New conversation'}
                      </p>
                    </div>
                    <Badge
                      variant={conv.mode === 'council' ? 'council' : 'optimizer'}
                      className="shrink-0 text-[10px]"
                    >
                      {conv.mode}
                    </Badge>
                    <Button
                      variant="ghost"
                      size="icon"
                      className="h-6 w-6 shrink-0 opacity-0 group-hover:opacity-100"
                      onClick={(e) => handleDeleteConversation(e, conv.id)}
                    >
                      <Trash2 className="h-3 w-3" />
                    </Button>
                  </button>
                ))}
              </div>
            </div>
          ))}

          {conversations.length === 0 && (
            <div className="py-8 text-center text-sm text-muted-foreground">
              No conversations yet.
              <br />
              Start a new chat!
            </div>
          )}
        </ScrollArea>

        {/* Footer */}
        <div className="border-t p-3">
          <p className="text-center text-xs text-muted-foreground">
            Powered by multiple AI models
          </p>
        </div>
      </aside>
    </>
  )
}

export default Sidebar

import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { Eye, User, Bot } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Avatar, AvatarFallback } from '@/components/ui/avatar'
import { useUIStore } from '@/stores'
import type { Message } from '@/types'
import { cn, formatTime } from '@/lib/utils'

interface MessageBubbleProps {
  message: Message
}

export function MessageBubble({ message }: MessageBubbleProps) {
  const { openCouncilView, openOptimizerView } = useUIStore()
  const isUser = message.role === 'user'
  const metadata = message.metadata_ as Record<string, unknown> | undefined
  const modeValue = metadata?.mode
  const mode: 'council' | 'optimizer' | undefined =
    modeValue === 'council' || modeValue === 'optimizer' ? modeValue : undefined

  const handleViewDetails = () => {
    if (mode === 'council' && metadata?.council_response) {
      // For now, open council view with the conversation ID
      openCouncilView(message.conversation_id)
    } else if (mode === 'optimizer' && metadata?.optimizer_response) {
      openOptimizerView(message.conversation_id)
    }
  }

  const hasDetails =
    (mode === 'council' && !!metadata?.council_response) ||
    (mode === 'optimizer' && !!metadata?.optimizer_response)

  return (
    <div
      className={cn(
        'group flex gap-3 py-4',
        isUser ? 'flex-row-reverse' : 'flex-row'
      )}
    >
      <Avatar size="sm" className="mt-1 shrink-0">
        <AvatarFallback
          className={cn(
            isUser
              ? 'bg-primary text-primary-foreground'
              : mode === 'council'
                ? 'bg-[hsl(var(--council))] text-[hsl(var(--council-foreground))]'
                : 'bg-[hsl(var(--optimizer))] text-[hsl(var(--optimizer-foreground))]'
          )}
        >
          {isUser ? <User className="h-4 w-4" /> : <Bot className="h-4 w-4" />}
        </AvatarFallback>
      </Avatar>

      <div
        className={cn(
          'flex max-w-[80%] flex-col gap-2',
          isUser ? 'items-end' : 'items-start'
        )}
      >
        <div className="flex items-center gap-2 text-xs text-muted-foreground">
          <span>{isUser ? 'You' : 'Polyarch'}</span>
          {!isUser && mode && (
            <Badge
              variant={mode === 'council' ? 'council' : 'optimizer'}
              className="text-[10px]"
            >
              {mode}
            </Badge>
          )}
          <span>{formatTime(message.created_at)}</span>
        </div>

        <div
          className={cn(
            'rounded-2xl px-4 py-2',
            isUser
              ? 'bg-primary text-primary-foreground'
              : 'bg-muted'
          )}
        >
          {isUser ? (
            <p className="whitespace-pre-wrap">{message.content}</p>
          ) : (
            <div className="markdown-content">
              <ReactMarkdown remarkPlugins={[remarkGfm]}>
                {message.content}
              </ReactMarkdown>
            </div>
          )}
        </div>

        {hasDetails && !isUser && (
          <Button
            variant="ghost"
            size="sm"
            className="h-7 gap-1 text-xs opacity-0 transition-opacity group-hover:opacity-100"
            onClick={handleViewDetails}
          >
            <Eye className="h-3 w-3" />
            View {mode === 'council' ? 'Council' : 'Routing'} Details
          </Button>
        )}
      </div>
    </div>
  )
}

export default MessageBubble

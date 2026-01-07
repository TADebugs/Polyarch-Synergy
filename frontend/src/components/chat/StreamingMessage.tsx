import { Bot } from 'lucide-react'
import { Avatar, AvatarFallback } from '@/components/ui/avatar'
import { Badge } from '@/components/ui/badge'
import { Skeleton } from '@/components/ui/skeleton'
import { useModeStore } from '@/stores'
import { cn } from '@/lib/utils'

interface StreamingMessageProps {
  content: string
  isLoading?: boolean
}

export function StreamingMessage({ content, isLoading = false }: StreamingMessageProps) {
  const { mode } = useModeStore()

  return (
    <div className="flex gap-3 py-4">
      {/* Avatar */}
      <Avatar size="sm" className="mt-1 shrink-0">
        <AvatarFallback
          className={cn(
            mode === 'council'
              ? 'bg-[hsl(var(--council))] text-[hsl(var(--council-foreground))]'
              : 'bg-[hsl(var(--optimizer))] text-[hsl(var(--optimizer-foreground))]'
          )}
        >
          <Bot className="h-4 w-4" />
        </AvatarFallback>
      </Avatar>

      {/* Message content */}
      <div className="flex max-w-[80%] flex-col gap-2">
        {/* Header */}
        <div className="flex items-center gap-2 text-xs text-muted-foreground">
          <span>Polyarch</span>
          <Badge
            variant={mode === 'council' ? 'council' : 'optimizer'}
            className="text-[10px]"
          >
            {mode}
          </Badge>
          <span className="flex items-center gap-1">
            <span className="relative flex h-2 w-2">
              <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-primary opacity-75" />
              <span className="relative inline-flex h-2 w-2 rounded-full bg-primary" />
            </span>
            {mode === 'council' ? 'Council deliberating...' : 'Optimizing...'}
          </span>
        </div>

        {/* Message body */}
        <div className="rounded-2xl bg-muted px-4 py-2">
          {isLoading && !content ? (
            <div className="space-y-2">
              <Skeleton className="h-4 w-[250px]" />
              <Skeleton className="h-4 w-[200px]" />
              <Skeleton className="h-4 w-[150px]" />
            </div>
          ) : (
            <div className="markdown-content">
              <p className="whitespace-pre-wrap">
                {content}
                <span className="inline-block h-4 w-0.5 animate-pulse bg-foreground" />
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default StreamingMessage

import { useEffect, useRef } from 'react'
import { ScrollArea } from '@/components/ui/scroll-area'
import { MessageBubble } from './MessageBubble'
import { StreamingMessage } from './StreamingMessage'
import { useChatStore, useModeStore } from '@/stores'
import { Users, Zap } from 'lucide-react'

export function MessageList() {
  const { messages, isStreaming, streamingContent } = useChatStore()
  const { mode } = useModeStore()
  const scrollRef = useRef<HTMLDivElement>(null)
  const bottomRef = useRef<HTMLDivElement>(null)

  // Auto-scroll to bottom when new messages arrive
  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, streamingContent])

  if (messages.length === 0 && !isStreaming) {
    return (
      <div className="flex h-full flex-col items-center justify-center px-4">
        <div className="mb-6 flex h-16 w-16 items-center justify-center rounded-2xl bg-gradient-to-br from-[hsl(var(--council))] to-[hsl(var(--optimizer))]">
          {mode === 'council' ? (
            <Users className="h-8 w-8 text-white" />
          ) : (
            <Zap className="h-8 w-8 text-white" />
          )}
        </div>
        <h2 className="mb-2 text-2xl font-semibold">
          Welcome to Polyarch Synergy
        </h2>
        <p className="mb-6 max-w-md text-center text-muted-foreground">
          {mode === 'council'
            ? 'Multiple AI models will debate your question anonymously, reaching a consensus through transparent deliberation.'
            : 'Your task will be intelligently routed to the best AI models based on their strengths, with full visibility into the optimization process.'}
        </p>
        <div className="grid max-w-2xl gap-3 sm:grid-cols-2">
          <SuggestionCard
            title="Analyze a complex problem"
            description="Let multiple perspectives weigh in"
          />
          <SuggestionCard
            title="Get creative ideas"
            description="Combine diverse AI strengths"
          />
          <SuggestionCard
            title="Debug code issues"
            description="Multiple models verify solutions"
          />
          <SuggestionCard
            title="Research a topic"
            description="Comprehensive multi-model analysis"
          />
        </div>
      </div>
    )
  }

  return (
    <ScrollArea className="h-full" ref={scrollRef}>
      <div className="mx-auto max-w-3xl px-4 py-4">
        {messages.map((message) => (
          <MessageBubble key={message.id} message={message} />
        ))}

        {isStreaming && (
          <StreamingMessage
            content={streamingContent}
            isLoading={!streamingContent}
          />
        )}

        <div ref={bottomRef} />
      </div>
    </ScrollArea>
  )
}

function SuggestionCard({
  title,
  description,
}: {
  title: string
  description: string
}) {
  const { setInputValue } = useChatStore()

  return (
    <button
      className="rounded-lg border bg-card p-4 text-left transition-colors hover:bg-accent"
      onClick={() => setInputValue(title)}
    >
      <h3 className="mb-1 font-medium">{title}</h3>
      <p className="text-sm text-muted-foreground">{description}</p>
    </button>
  )
}

export default MessageList

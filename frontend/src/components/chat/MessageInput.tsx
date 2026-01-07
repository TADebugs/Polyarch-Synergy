import { useRef, useEffect, KeyboardEvent } from 'react'
import { Send, Square } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Textarea } from '@/components/ui/textarea'
import { useChatStore, useModeStore } from '@/stores'
import { cn } from '@/lib/utils'

interface MessageInputProps {
  onSend: (content: string) => void
  onCancel?: () => void
  disabled?: boolean
}

export function MessageInput({ onSend, onCancel, disabled }: MessageInputProps) {
  const { inputValue, setInputValue, isStreaming } = useChatStore()
  const { mode } = useModeStore()
  const textareaRef = useRef<HTMLTextAreaElement>(null)

  // Auto-focus on mount
  useEffect(() => {
    textareaRef.current?.focus()
  }, [])

  // Auto-resize textarea
  useEffect(() => {
    const textarea = textareaRef.current
    if (textarea) {
      textarea.style.height = 'auto'
      textarea.style.height = `${Math.min(textarea.scrollHeight, 200)}px`
    }
  }, [inputValue])

  const handleSubmit = () => {
    if (!inputValue.trim() || disabled || isStreaming) return
    onSend(inputValue.trim())
    setInputValue('')
  }

  const handleKeyDown = (e: KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSubmit()
    }
  }

  const handleCancel = () => {
    onCancel?.()
  }

  return (
    <div className="border-t bg-background p-4">
      <div className="mx-auto max-w-3xl">
        <div className="relative flex items-end gap-2">
          <div className="relative flex-1">
            <Textarea
              ref={textareaRef}
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder={
                mode === 'council'
                  ? 'Ask the council a question...'
                  : 'What would you like to optimize?'
              }
              className={cn(
                'min-h-[52px] max-h-[200px] resize-none pr-12',
                disabled && 'opacity-50'
              )}
              disabled={disabled || isStreaming}
              rows={1}
            />
            <div className="absolute bottom-2 right-2 flex items-center gap-1">
              {isStreaming ? (
                <Button
                  size="icon"
                  variant="ghost"
                  className="h-8 w-8 text-destructive hover:bg-destructive/10"
                  onClick={handleCancel}
                >
                  <Square className="h-4 w-4 fill-current" />
                  <span className="sr-only">Stop generating</span>
                </Button>
              ) : (
                <Button
                  size="icon"
                  variant={mode === 'council' ? 'council' : 'optimizer'}
                  className="h-8 w-8"
                  onClick={handleSubmit}
                  disabled={!inputValue.trim() || disabled}
                >
                  <Send className="h-4 w-4" />
                  <span className="sr-only">Send message</span>
                </Button>
              )}
            </div>
          </div>
        </div>
        <p className="mt-2 text-center text-xs text-muted-foreground">
          {mode === 'council' ? (
            <>
              <span className="font-medium text-[hsl(var(--council))]">Council Mode:</span>{' '}
              Multiple AI models will debate anonymously
            </>
          ) : (
            <>
              <span className="font-medium text-[hsl(var(--optimizer))]">Optimizer Mode:</span>{' '}
              Tasks routed to best-suited models
            </>
          )}
        </p>
      </div>
    </div>
  )
}

export default MessageInput

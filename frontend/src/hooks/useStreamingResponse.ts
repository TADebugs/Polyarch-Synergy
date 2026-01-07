import { useCallback, useRef, useEffect } from 'react'
import { wsClient } from '@/services/websocket'
import { useChatStore } from '@/stores'
import { generateId } from '@/lib/utils'
import type { Mode } from '@/types'
import type { CouncilResponse, CouncilRound } from '@/types/council'
import type { OptimizerResponse, RoutingPlan, SubtaskResult } from '@/types/optimizer'

interface UseStreamingResponseOptions {
  onCouncilRound?: (round: CouncilRound) => void
  onCouncilComplete?: (response: CouncilResponse) => void
  onRoutingPlan?: (plan: RoutingPlan) => void
  onSubtaskResult?: (result: SubtaskResult) => void
  onOptimizerComplete?: (response: OptimizerResponse) => void
  onError?: (error: string) => void
}

export function useStreamingResponse(options: UseStreamingResponseOptions = {}) {
  const {
    setIsStreaming,
    setStreamingContent,
    appendStreamingContent,
    addMessage,
    updateConversation,
  } = useChatStore()

  const isActiveRef = useRef(false)
  const currentConversationRef = useRef<string | null>(null)
  const currentModeRef = useRef<Mode | null>(null)

  // Ensure WebSocket is connected
  useEffect(() => {
    if (!wsClient.isConnected()) {
      wsClient.connect()
    }
  }, [])

  const startStream = useCallback(
    (conversationId: string | null, content: string, mode: Mode) => {
      // Reset streaming state
      setIsStreaming(true)
      setStreamingContent('')
      isActiveRef.current = true
      currentConversationRef.current = conversationId
      currentModeRef.current = mode

      // Ensure connection before sending
      if (!wsClient.isConnected()) {
        wsClient.connect()
        // Wait a bit for connection
        setTimeout(() => {
          sendRequest(conversationId, content, mode)
        }, 500)
      } else {
        sendRequest(conversationId, content, mode)
      }
    },
    [setIsStreaming, setStreamingContent]
  )

  const sendRequest = useCallback(
    (conversationId: string | null, content: string, mode: Mode) => {
      if (mode === 'council') {
        wsClient.startCouncil(content, conversationId, {
          onStart: (data) => {
            console.log('[Council] Started:', data)
            const question = data?.question || 'Unknown question'
            const maxRounds = data?.max_rounds || '?'
            appendStreamingContent(`**Council deliberation started**\n\nQuestion: ${question}\nMax rounds: ${maxRounds}\n\n---\n\n`)
          },
          onRound: (round) => {
            console.log('[Council] Round completed:', round.round_number)
            // Build round summary
            let roundContent = `### Round ${round.round_number}\n\n`
            round.responses.forEach((response, idx) => {
              roundContent += `**Agent ${idx + 1}** (Confidence: ${Math.round(response.confidence * 100)}%)\n`
              roundContent += `${response.response}\n\n`
            })
            roundContent += `**Convergence Level:** ${Math.round(round.evaluation.convergence_level * 100)}%\n\n`
            if (round.evaluation.guidance_for_next_round) {
              roundContent += `*Guidance:* ${round.evaluation.guidance_for_next_round}\n\n`
            }
            roundContent += '---\n\n'
            appendStreamingContent(roundContent)
            options.onCouncilRound?.(round)
          },
          onComplete: (response) => {
            console.log('[Council] Complete')
            // Add final decision to content
            let finalContent = `## Final Decision\n\n`
            finalContent += `**Decision:** ${response.decision.decision}\n\n`
            finalContent += `**Confidence:** ${Math.round(response.decision.confidence * 100)}%\n\n`
            finalContent += `**Reasoning:** ${response.decision.reasoning}\n\n`
            if (response.decision.key_insights.length > 0) {
              finalContent += `**Key Insights:**\n${response.decision.key_insights.map(i => `- ${i}`).join('\n')}\n\n`
            }
            appendStreamingContent(finalContent)

            // Save as message
            const fullContent = useChatStore.getState().streamingContent
            addMessage({
              id: generateId(),
              conversation_id: conversationId || '',
              role: 'assistant',
              content: fullContent,
              metadata_: {
                mode: 'council',
                council_response: response,
              },
              created_at: new Date().toISOString(),
            })

            // Update conversation
            if (conversationId) {
              updateConversation(conversationId, {
                updated_at: new Date().toISOString(),
              })
            }

            // Reset state
            setIsStreaming(false)
            setStreamingContent('')
            isActiveRef.current = false
            options.onCouncilComplete?.(response)
          },
          onError: (error) => {
            console.error('[Council] Error:', error)
            setIsStreaming(false)
            setStreamingContent('')
            isActiveRef.current = false
            options.onError?.(error)
          },
        })
      } else {
        // Optimizer mode
        wsClient.startOptimizer(content, conversationId, {
          onStart: (data) => {
            console.log('[Optimizer] Started:', data)
            const task = data?.task || 'Unknown task'
            appendStreamingContent(`**Task optimization started**\n\nTask: ${task}\n\n---\n\n`)
          },
          onRoutingPlan: (plan) => {
            console.log('[Optimizer] Routing plan ready')
            let planContent = `### Routing Plan\n\n`
            planContent += `**Original Task:** ${plan.original_task}\n\n`
            planContent += `**Subtasks:**\n`
            plan.subtasks.forEach((subtask, idx) => {
              planContent += `${idx + 1}. **${subtask.description}**\n`
              planContent += `   - Type: ${subtask.task_type}\n`
              planContent += `   - Model: ${subtask.assigned_model}\n`
              planContent += `   - Reasoning: ${subtask.reasoning}\n\n`
            })
            planContent += `**Estimated Cost:** $${plan.estimated_cost.toFixed(4)}\n`
            planContent += `**Estimated Time:** ${plan.estimated_time_ms}ms\n\n---\n\n`
            appendStreamingContent(planContent)
            options.onRoutingPlan?.(plan)
          },
          onSubtaskResult: (result) => {
            console.log('[Optimizer] Subtask completed:', result.subtask.id)
            let resultContent = `### Subtask Complete: ${result.subtask.description}\n\n`
            resultContent += `**Model:** ${result.subtask.assigned_model}\n`
            resultContent += `**Output:**\n${result.output}\n\n`
            if (result.verification) {
              resultContent += `**Verification:** ${result.verification.passed ? '✅ Passed' : '❌ Failed'}\n`
              if (result.verification.issues.length > 0) {
                resultContent += `Issues: ${result.verification.issues.join(', ')}\n`
              }
            }
            resultContent += `*Tokens: ${result.token_count} | Time: ${result.response_time_ms}ms*\n\n---\n\n`
            appendStreamingContent(resultContent)
            options.onSubtaskResult?.(result)
          },
          onComplete: (response) => {
            console.log('[Optimizer] Complete')
            let finalContent = `## Final Result\n\n`
            finalContent += `${response.final_result.final_output}\n\n`
            finalContent += `**Summary:** ${response.final_result.summary}\n\n`
            finalContent += `**Quality Score:** ${Math.round(response.final_result.quality_score * 100)}%\n`
            finalContent += `**Models Used:** ${response.final_result.models_used.join(', ')}\n`
            finalContent += `**Total Cost:** $${response.total_cost.toFixed(4)}\n`
            finalContent += `**Total Time:** ${response.total_time_ms}ms\n`
            appendStreamingContent(finalContent)

            // Save as message
            const fullContent = useChatStore.getState().streamingContent
            addMessage({
              id: generateId(),
              conversation_id: conversationId || '',
              role: 'assistant',
              content: fullContent,
              metadata_: {
                mode: 'optimizer',
                optimizer_response: response,
              },
              created_at: new Date().toISOString(),
            })

            // Update conversation
            if (conversationId) {
              updateConversation(conversationId, {
                updated_at: new Date().toISOString(),
              })
            }

            // Reset state
            setIsStreaming(false)
            setStreamingContent('')
            isActiveRef.current = false
            options.onOptimizerComplete?.(response)
          },
          onError: (error) => {
            console.error('[Optimizer] Error:', error)
            setIsStreaming(false)
            setStreamingContent('')
            isActiveRef.current = false
            options.onError?.(error)
          },
        })
      }
    },
    [appendStreamingContent, addMessage, updateConversation, setIsStreaming, setStreamingContent, options]
  )

  const cancelStream = useCallback(() => {
    if (isActiveRef.current) {
      wsClient.cancel()
      setIsStreaming(false)
      setStreamingContent('')
      isActiveRef.current = false
    }
  }, [setIsStreaming, setStreamingContent])

  return {
    startStream,
    cancelStream,
    isStreaming: isActiveRef.current,
  }
}

export default useStreamingResponse

import { useQuery } from '@tanstack/react-query'
import * as api from '@/services/api'
import type { CouncilDecisionRecord, ModelResponseRecord, CouncilRound, ConsensusMetrics } from '@/types/council'

export function useCouncilDecision(decisionId: string | null) {
  return useQuery({
    queryKey: ['council', 'decision', decisionId],
    queryFn: () => api.getCouncilDecision(decisionId!),
    enabled: !!decisionId,
    staleTime: Infinity, // Council decisions don't change
  })
}

export function useCouncilHistory(conversationId: string | null) {
  return useQuery({
    queryKey: ['council', 'history', conversationId],
    queryFn: () => api.getCouncilHistory(conversationId!),
    enabled: !!conversationId,
  })
}

// Helper to organize responses by round
export function organizeByRounds(decision: CouncilDecisionRecord): CouncilRound[] {
  if (!decision.model_responses) return []

  const roundsMap = new Map<number, ModelResponseRecord[]>()

  decision.model_responses.forEach((response) => {
    const existing = roundsMap.get(response.round_number) || []
    existing.push(response)
    roundsMap.set(response.round_number, existing)
  })

  const rounds: CouncilRound[] = []
  roundsMap.forEach((responses, round_number) => {
    // Convert ModelResponseRecord to AgentResponse format
    rounds.push({
      round_number,
      responses: responses.map((r) => ({
        agent_id: r.id,
        response: r.original_response,
        confidence: r.evaluation_score || 0,
        key_points: [], // Not available in this format
      })),
      evaluation: {
        summary: '',
        convergence_level: decision.final_confidence || 0,
        areas_of_agreement: [],
        areas_of_disagreement: [],
      },
    })
  })

  return rounds.sort((a, b) => a.round_number - b.round_number)
}

// Helper to get leader response
export function getLeaderResponse(decision: CouncilDecisionRecord): ModelResponseRecord | null {
  if (!decision.model_responses) return null
  return decision.model_responses.find((r) => r.is_leader) || null
}

// Helper to calculate consensus metrics
export function calculateConsensus(decision: CouncilDecisionRecord): ConsensusMetrics {
  if (!decision.model_responses || decision.model_responses.length === 0) {
    return {
      agreementPercentage: decision.final_confidence ? decision.final_confidence * 100 : 0,
      averageConfidence: 0,
      areasOfAgreement: [],
      areasOfDisagreement: [],
    }
  }

  const scores = decision.model_responses
    .filter((r) => r.evaluation_score !== undefined && r.evaluation_score !== null)
    .map((r) => r.evaluation_score!)

  if (scores.length === 0) {
    return {
      agreementPercentage: decision.final_confidence ? decision.final_confidence * 100 : 0,
      averageConfidence: 0,
      areasOfAgreement: [],
      areasOfDisagreement: [],
    }
  }

  const averageConfidence = scores.reduce((sum: number, s: number) => sum + s, 0) / scores.length

  // Agreement percentage based on score variance
  const variance = scores.reduce((sum: number, s: number) => sum + Math.pow(s - averageConfidence, 2), 0) / scores.length
  const agreementPercentage = Math.max(0, 100 - variance * 100)

  return {
    agreementPercentage,
    averageConfidence,
    areasOfAgreement: [],
    areasOfDisagreement: [],
  }
}

export default useCouncilDecision

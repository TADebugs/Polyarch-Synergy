// Backend schema types for Council mode

export interface CouncilRequest {
  question: string
  max_rounds?: number
  convergence_threshold?: number
}

export interface CouncilDecision {
  decision: string
  confidence: number
  reasoning: string
  dissenting_views: string[]
  key_insights: string[]
}

export interface AgentResponse {
  agent_id: string
  response: string
  confidence: number
  key_points: string[]
}

export interface RoundEvaluation {
  summary: string
  convergence_level: number
  areas_of_agreement: string[]
  areas_of_disagreement: string[]
  guidance_for_next_round?: string
}

export interface CouncilRound {
  round_number: number
  responses: AgentResponse[]
  evaluation: RoundEvaluation
}

export interface CouncilResponse {
  question: string
  decision: CouncilDecision
  rounds: CouncilRound[]
  total_rounds: number
  convergence_achieved: boolean
  model_mapping: Record<string, string>
}

// Database model types
export interface CouncilDecisionRecord {
  id: string
  message_id: string
  leader_model?: string
  total_rounds: number
  final_confidence?: number
  convergence_achieved: boolean
  created_at: string
  model_responses?: ModelResponseRecord[]
}

export interface ModelResponseRecord {
  id: string
  council_decision_id: string
  model_name: string
  round_number: number
  is_leader: boolean
  original_response: string
  anonymized_response?: string
  evaluation_score?: number
  token_count?: number
  response_time_ms?: number
  created_at: string
}

export interface CouncilHistory {
  conversation_id: string
  decisions: CouncilDecisionRecord[]
}

// Display types for UI
export interface AgentDisplay {
  agentNumber: number
  agentId: string
  response: string
  confidence: number
  keyPoints: string[]
  roundNumber: number
}

export interface LeaderDisplay {
  model: string
  decision: string
  confidence: number
  reasoning: string
}

// Helper to calculate consensus metrics
export interface ConsensusMetrics {
  agreementPercentage: number
  averageConfidence: number
  areasOfAgreement: string[]
  areasOfDisagreement: string[]
}

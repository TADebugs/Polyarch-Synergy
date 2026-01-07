// Backend schema types for Optimizer mode

export interface OptimizerRequest {
  task: string
  enable_verification?: boolean
}

export interface Subtask {
  id: string
  description: string
  task_type: SubtaskType
  assigned_model: string
  reasoning: string
  dependencies: string[]
}

export type SubtaskType =
  | 'analysis'
  | 'reasoning'
  | 'code'
  | 'creative'
  | 'formatting'
  | 'verification'
  | 'synthesis'

export interface RoutingPlan {
  original_task: string
  subtasks: Subtask[]
  estimated_cost: number
  estimated_time_ms: number
}

export interface Verification {
  passed: boolean
  issues: string[]
  suggestions: string[]
}

export interface SubtaskResult {
  subtask: Subtask
  output: string
  verification?: Verification
  token_count: number
  response_time_ms: number
}

export interface FinalResult {
  final_output: string
  summary: string
  quality_score: number
  models_used: string[]
}

export interface OptimizerResponse {
  original_task: string
  routing_plan: RoutingPlan
  subtask_results: SubtaskResult[]
  final_result: FinalResult
  total_cost: number
  total_time_ms: number
}

// Database model types
export interface TaskRoutingLog {
  id: string
  message_id: string
  task_type?: string
  assigned_model?: string
  reasoning?: string
  subtasks?: Subtask[]
  verifications?: Record<string, Verification>
  cost_estimate?: number
  execution_time_ms?: number
  created_at: string
}

// Analytics
export interface OptimizerAnalytics {
  total_tasks: number
  total_cost: number
  average_cost: number
  total_time_ms: number
  average_time_ms: number
  model_usage: Record<string, number>
  task_type_distribution: Record<string, number>
}

// Model capabilities
export interface ModelCapability {
  model: string
  displayName: string
  strengths: string[]
  weaknesses: string[]
  costPer1kTokens: {
    input: number
    output: number
  }
  avgResponseTimeMs: number
}

export const MODEL_CAPABILITIES: Record<string, ModelCapability> = {
  'claude-sonnet-4-20250514': {
    model: 'claude-sonnet-4-20250514',
    displayName: 'Claude Sonnet 4',
    strengths: ['reasoning', 'code', 'analysis', 'long_context'],
    weaknesses: ['speed', 'cost'],
    costPer1kTokens: { input: 0.003, output: 0.015 },
    avgResponseTimeMs: 3500,
  },
  'claude-haiku-3-5-20241022': {
    model: 'claude-haiku-3-5-20241022',
    displayName: 'Claude Haiku 3.5',
    strengths: ['speed', 'cost', 'simple_tasks'],
    weaknesses: ['complex_reasoning', 'long_context'],
    costPer1kTokens: { input: 0.00025, output: 0.00125 },
    avgResponseTimeMs: 1000,
  },
  'gpt-4o': {
    model: 'gpt-4o',
    displayName: 'GPT-4o',
    strengths: ['creativity', 'general', 'multimodal'],
    weaknesses: ['verbosity', 'cost'],
    costPer1kTokens: { input: 0.0025, output: 0.01 },
    avgResponseTimeMs: 2800,
  },
  'gpt-4o-mini': {
    model: 'gpt-4o-mini',
    displayName: 'GPT-4o Mini',
    strengths: ['speed', 'cost', 'json_mode'],
    weaknesses: ['complex_tasks', 'depth'],
    costPer1kTokens: { input: 0.00015, output: 0.0006 },
    avgResponseTimeMs: 1200,
  },
  'gemini-1.5-pro': {
    model: 'gemini-1.5-pro',
    displayName: 'Gemini 1.5 Pro',
    strengths: ['multimodal', 'long_context', 'reasoning'],
    weaknesses: ['consistency'],
    costPer1kTokens: { input: 0.00125, output: 0.005 },
    avgResponseTimeMs: 2000,
  },
  'gemini-1.5-flash': {
    model: 'gemini-1.5-flash',
    displayName: 'Gemini 1.5 Flash',
    strengths: ['speed', 'cost', 'multimodal'],
    weaknesses: ['complex_reasoning'],
    costPer1kTokens: { input: 0.000075, output: 0.0003 },
    avgResponseTimeMs: 800,
  },
}

// Graph visualization types
export interface TaskGraphNode {
  id: string
  type: 'input' | 'subtask' | 'model' | 'output'
  label: string
  data: {
    subtask?: Subtask
    result?: SubtaskResult
    model?: string
  }
  position: { x: number; y: number }
}

export interface TaskGraphEdge {
  id: string
  source: string
  target: string
  animated?: boolean
  label?: string
}

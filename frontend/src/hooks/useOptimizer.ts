import { useQuery } from '@tanstack/react-query'
import * as api from '@/services/api'
import type { TaskRoutingLog, Subtask, TaskGraphNode, TaskGraphEdge, Verification } from '@/types/optimizer'

export function useTaskRouting(routingId: string | null) {
  return useQuery({
    queryKey: ['optimizer', 'routing', routingId],
    queryFn: () => api.getTaskRouting(routingId!),
    enabled: !!routingId,
    staleTime: Infinity, // Task routing logs don't change
  })
}

export function useOptimizerAnalytics() {
  return useQuery({
    queryKey: ['optimizer', 'analytics'],
    queryFn: () => api.getOptimizerAnalytics(),
    staleTime: 1000 * 60 * 5, // 5 minutes
  })
}

// Helper to convert routing to graph nodes and edges
export function convertToGraph(routing: TaskRoutingLog): {
  nodes: TaskGraphNode[]
  edges: TaskGraphEdge[]
} {
  const nodes: TaskGraphNode[] = []
  const edges: TaskGraphEdge[] = []

  if (!routing.subtasks || routing.subtasks.length === 0) {
    return { nodes, edges }
  }

  // Add input node
  nodes.push({
    id: 'input',
    type: 'input',
    label: 'User Query',
    data: {},
    position: { x: 250, y: 0 },
  })

  // Add subtask nodes
  const subtaskY = 100
  const subtaskSpacing = 200
  const startX = 250 - ((routing.subtasks.length - 1) * subtaskSpacing) / 2

  routing.subtasks.forEach((subtask: Subtask, index: number) => {
    const nodeId = `subtask-${subtask.id}`

    nodes.push({
      id: nodeId,
      type: 'subtask',
      label: subtask.description,
      data: {
        subtask,
        model: subtask.assigned_model,
      },
      position: { x: startX + index * subtaskSpacing, y: subtaskY },
    })

    // Edge from input to subtask
    edges.push({
      id: `input-${nodeId}`,
      source: 'input',
      target: nodeId,
    })
  })

  // Add output node
  nodes.push({
    id: 'output',
    type: 'output',
    label: 'Final Output',
    data: {},
    position: { x: 250, y: subtaskY + 150 },
  })

  // Edges from subtasks to output
  routing.subtasks.forEach((subtask: Subtask) => {
    edges.push({
      id: `subtask-${subtask.id}-output`,
      source: `subtask-${subtask.id}`,
      target: 'output',
    })
  })

  return { nodes, edges }
}

// Helper to calculate metrics
export function calculateMetrics(routing: TaskRoutingLog): {
  totalCost: number
  totalTime: number
  modelsUsed: string[]
  totalTasks: number
} {
  const subtasks = routing.subtasks || []

  const totalCost = routing.cost_estimate || 0
  const totalTime = routing.execution_time_ms || 0
  const modelsUsed = [...new Set(subtasks.map((s: Subtask) => s.assigned_model))]
  const totalTasks = subtasks.length

  return {
    totalCost,
    totalTime,
    modelsUsed,
    totalTasks,
  }
}

// Helper to get verification status
export function getVerificationStatus(routing: TaskRoutingLog): {
  verified: number
  failed: number
  total: number
} {
  const verifications = routing.verifications || {}
  const verificationValues = Object.values(verifications) as Verification[]

  return {
    verified: verificationValues.filter((v: Verification) => v.passed).length,
    failed: verificationValues.filter((v: Verification) => !v.passed).length,
    total: verificationValues.length,
  }
}

export default useTaskRouting

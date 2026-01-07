import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import type { Mode } from '@/types'

// Local config types for frontend settings
export interface CouncilConfig {
  maxRounds: number
  minConfidence: number
  agentCount: number
  evaluationCriteria: Record<string, number>
}

export interface OptimizerConfig {
  optimizeFor: 'cost' | 'speed' | 'quality' | 'balanced'
  maxSubtasks: number
  enableVerification: boolean
  preferredModels?: string[]
}

interface ModeState {
  // Current mode
  mode: Mode

  // Council configuration
  councilConfig: CouncilConfig

  // Optimizer configuration
  optimizerConfig: OptimizerConfig

  // Actions
  setMode: (mode: Mode) => void
  toggleMode: () => void

  setCouncilConfig: (config: Partial<CouncilConfig>) => void
  resetCouncilConfig: () => void

  setOptimizerConfig: (config: Partial<OptimizerConfig>) => void
  resetOptimizerConfig: () => void

  reset: () => void
}

const defaultCouncilConfig: CouncilConfig = {
  maxRounds: 3,
  minConfidence: 0.7,
  agentCount: 5,
  evaluationCriteria: {
    reasoning: 0.4,
    accuracy: 0.3,
    clarity: 0.2,
    creativity: 0.1,
  },
}

const defaultOptimizerConfig: OptimizerConfig = {
  optimizeFor: 'balanced',
  maxSubtasks: 5,
  enableVerification: true,
  preferredModels: undefined,
}

const initialState = {
  mode: 'council' as Mode,
  councilConfig: defaultCouncilConfig,
  optimizerConfig: defaultOptimizerConfig,
}

export const useModeStore = create<ModeState>()(
  persist(
    (set) => ({
      ...initialState,

      setMode: (mode) => set({ mode }),

      toggleMode: () =>
        set((state) => ({
          mode: state.mode === 'council' ? 'optimizer' : 'council',
        })),

      setCouncilConfig: (config) =>
        set((state) => ({
          councilConfig: { ...state.councilConfig, ...config },
        })),

      resetCouncilConfig: () => set({ councilConfig: defaultCouncilConfig }),

      setOptimizerConfig: (config) =>
        set((state) => ({
          optimizerConfig: { ...state.optimizerConfig, ...config },
        })),

      resetOptimizerConfig: () => set({ optimizerConfig: defaultOptimizerConfig }),

      reset: () => set(initialState),
    }),
    {
      name: 'polyarch-mode-storage',
    }
  )
)

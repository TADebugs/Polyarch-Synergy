import { create } from 'zustand'

type ToastType = 'success' | 'error' | 'warning' | 'info'

interface Toast {
  id: string
  type: ToastType
  title: string
  description?: string
  duration?: number
}

interface UIState {
  // Loading states
  isLoading: boolean
  loadingMessage: string | null

  // Sidebar
  isSidebarOpen: boolean
  isSidebarCollapsed: boolean

  // Modals
  isCouncilViewOpen: boolean
  councilViewDecisionId: string | null

  isOptimizerViewOpen: boolean
  optimizerViewRoutingId: string | null

  isSettingsOpen: boolean

  // Toasts
  toasts: Toast[]

  // Connection status
  isConnected: boolean
  isReconnecting: boolean

  // Actions
  setLoading: (isLoading: boolean, message?: string) => void

  setSidebarOpen: (isOpen: boolean) => void
  setSidebarCollapsed: (isCollapsed: boolean) => void
  toggleSidebar: () => void

  openCouncilView: (decisionId: string) => void
  closeCouncilView: () => void

  openOptimizerView: (routingId: string) => void
  closeOptimizerView: () => void

  openSettings: () => void
  closeSettings: () => void

  addToast: (toast: Omit<Toast, 'id'>) => void
  removeToast: (id: string) => void
  clearToasts: () => void

  setConnected: (isConnected: boolean) => void
  setReconnecting: (isReconnecting: boolean) => void

  reset: () => void
}

const initialState = {
  isLoading: false,
  loadingMessage: null,
  isSidebarOpen: true,
  isSidebarCollapsed: false,
  isCouncilViewOpen: false,
  councilViewDecisionId: null,
  isOptimizerViewOpen: false,
  optimizerViewRoutingId: null,
  isSettingsOpen: false,
  toasts: [],
  isConnected: true,
  isReconnecting: false,
}

let toastIdCounter = 0

export const useUIStore = create<UIState>()((set) => ({
  ...initialState,

  setLoading: (isLoading, message) =>
    set({ isLoading, loadingMessage: message ?? null }),

  setSidebarOpen: (isOpen) => set({ isSidebarOpen: isOpen }),

  setSidebarCollapsed: (isCollapsed) => set({ isSidebarCollapsed: isCollapsed }),

  toggleSidebar: () =>
    set((state) => ({ isSidebarOpen: !state.isSidebarOpen })),

  openCouncilView: (decisionId) =>
    set({
      isCouncilViewOpen: true,
      councilViewDecisionId: decisionId,
    }),

  closeCouncilView: () =>
    set({
      isCouncilViewOpen: false,
      councilViewDecisionId: null,
    }),

  openOptimizerView: (routingId) =>
    set({
      isOptimizerViewOpen: true,
      optimizerViewRoutingId: routingId,
    }),

  closeOptimizerView: () =>
    set({
      isOptimizerViewOpen: false,
      optimizerViewRoutingId: null,
    }),

  openSettings: () => set({ isSettingsOpen: true }),

  closeSettings: () => set({ isSettingsOpen: false }),

  addToast: (toast) => {
    const id = `toast-${++toastIdCounter}`
    set((state) => ({
      toasts: [...state.toasts, { ...toast, id }],
    }))

    // Auto-remove after duration
    const duration = toast.duration ?? 5000
    if (duration > 0) {
      setTimeout(() => {
        set((state) => ({
          toasts: state.toasts.filter((t) => t.id !== id),
        }))
      }, duration)
    }
  },

  removeToast: (id) =>
    set((state) => ({
      toasts: state.toasts.filter((t) => t.id !== id),
    })),

  clearToasts: () => set({ toasts: [] }),

  setConnected: (isConnected) => set({ isConnected }),

  setReconnecting: (isReconnecting) => set({ isReconnecting }),

  reset: () => set(initialState),
}))

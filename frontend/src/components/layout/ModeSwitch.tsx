import { Users, Zap } from 'lucide-react'
import { useModeStore } from '@/stores'
import { cn } from '@/lib/utils'

export function ModeSwitch() {
  const { mode, setMode } = useModeStore()

  return (
    <div className="flex items-center rounded-lg border bg-muted p-1">
      <button
        className={cn(
          'flex items-center gap-1.5 rounded-md px-3 py-1.5 text-sm font-medium transition-all',
          mode === 'council'
            ? 'bg-[hsl(var(--council))] text-[hsl(var(--council-foreground))] shadow-sm'
            : 'text-muted-foreground hover:text-foreground'
        )}
        onClick={() => setMode('council')}
      >
        <Users className="h-4 w-4" />
        <span className="hidden sm:inline">Council</span>
      </button>
      <button
        className={cn(
          'flex items-center gap-1.5 rounded-md px-3 py-1.5 text-sm font-medium transition-all',
          mode === 'optimizer'
            ? 'bg-[hsl(var(--optimizer))] text-[hsl(var(--optimizer-foreground))] shadow-sm'
            : 'text-muted-foreground hover:text-foreground'
        )}
        onClick={() => setMode('optimizer')}
      >
        <Zap className="h-4 w-4" />
        <span className="hidden sm:inline">Optimizer</span>
      </button>
    </div>
  )
}

export default ModeSwitch

import { Settings, Menu } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { ModeSwitch } from './ModeSwitch'
import { useUIStore } from '@/stores'

export function Header() {
  const { toggleSidebar, openSettings } = useUIStore()

  return (
    <header className="sticky top-0 z-40 flex h-14 items-center justify-between border-b bg-background/95 px-4 backdrop-blur supports-[backdrop-filter]:bg-background/60">
      <div className="flex items-center gap-3">
        <Button
          variant="ghost"
          size="icon"
          onClick={toggleSidebar}
          className="md:hidden"
        >
          <Menu className="h-5 w-5" />
          <span className="sr-only">Toggle sidebar</span>
        </Button>

        <div className="flex items-center gap-2">
          <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-gradient-to-br from-[hsl(var(--council))] to-[hsl(var(--optimizer))]">
            <span className="text-sm font-bold text-white">P</span>
          </div>
          <div className="hidden sm:block">
            <h1 className="text-lg font-semibold tracking-tight">
              Polyarch Synergy
            </h1>
            <p className="text-xs text-muted-foreground">
              Multiple Leaders, Combined Intelligence
            </p>
          </div>
        </div>
      </div>

      <div className="flex items-center gap-3">
        <ModeSwitch />

        <Button variant="ghost" size="icon" onClick={openSettings}>
          <Settings className="h-5 w-5" />
          <span className="sr-only">Settings</span>
        </Button>
      </div>
    </header>
  )
}

export default Header

import { Outlet } from 'react-router-dom'
import { Header } from './Header'
import { Sidebar } from './Sidebar'
import { useUIStore } from '@/stores'
import { cn } from '@/lib/utils'

export function MainLayout() {
  const { isSidebarOpen, isConnected, isReconnecting } = useUIStore()

  return (
    <div className="flex h-screen flex-col overflow-hidden bg-background">
      {/* Connection status banner */}
      {(!isConnected || isReconnecting) && (
        <div
          className={cn(
            'flex items-center justify-center py-1 text-xs font-medium text-white',
            isReconnecting ? 'bg-yellow-500' : 'bg-red-500'
          )}
        >
          {isReconnecting
            ? 'Reconnecting to server...'
            : 'Connection lost. Trying to reconnect...'}
        </div>
      )}

      <Header />

      <div className="flex flex-1 overflow-hidden">
        <Sidebar />

        <main
          className={cn(
            'flex-1 overflow-hidden transition-all duration-200',
            isSidebarOpen ? 'md:ml-0' : 'ml-0'
          )}
        >
          <Outlet />
        </main>
      </div>
    </div>
  )
}

export default MainLayout

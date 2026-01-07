# Polyarch Synergy Frontend

React + TypeScript frontend for Polyarch Synergy - a dual-mode AI system with council deliberation and intelligent task routing.

## Features

- **Dual Mode Interface**: Switch between Council and Optimizer modes
- **Real-time Streaming**: WebSocket-based streaming responses with auto-reconnect
- **System Theme Support**: Automatically adapts to light/dark OS preference
- **Conversation Management**: Create, view, and delete conversation history
- **Markdown Rendering**: Full markdown support in AI responses
- **Responsive Design**: Works on desktop and mobile

## Tech Stack

- **Framework**: React 18 + TypeScript
- **Build Tool**: Vite 5
- **Styling**: TailwindCSS with CSS variables for theming
- **State Management**: Zustand (persistent stores)
- **API Client**: Axios with retry logic, TanStack Query for caching
- **Routing**: React Router v6
- **Icons**: Lucide React
- **Markdown**: react-markdown + remark-gfm

## Project Structure

```
src/
├── components/
│   ├── chat/           # Chat interface components
│   │   ├── ChatInterface.tsx
│   │   ├── MessageList.tsx
│   │   ├── MessageInput.tsx
│   │   ├── MessageBubble.tsx
│   │   └── StreamingMessage.tsx
│   ├── layout/         # Layout components
│   │   ├── Header.tsx
│   │   ├── Sidebar.tsx
│   │   ├── MainLayout.tsx
│   │   └── ModeSwitch.tsx
│   └── ui/             # Reusable UI components (shadcn/ui style)
│       ├── button.tsx
│       ├── card.tsx
│       ├── dialog.tsx
│       └── ...
├── hooks/              # Custom React hooks
│   ├── useChat.ts
│   ├── useWebSocket.ts
│   ├── useStreamingResponse.ts
│   ├── useCouncil.ts
│   └── useOptimizer.ts
├── services/           # API and WebSocket clients
│   ├── api.ts          # Axios client with retry logic
│   └── websocket.ts    # WebSocket with auto-reconnect
├── stores/             # Zustand state stores
│   ├── chatStore.ts
│   ├── modeStore.ts
│   └── uiStore.ts
├── types/              # TypeScript type definitions
│   ├── chat.ts
│   ├── council.ts
│   ├── optimizer.ts
│   └── api.ts
├── lib/
│   └── utils.ts        # Utility functions (cn, formatters)
├── App.tsx
├── main.tsx
└── index.css           # Global styles + CSS variables
```

## Setup

```bash
# Install dependencies
pnpm install

# Copy environment file
cp .env.example .env

# Start development server
pnpm dev
```

The app will be available at http://localhost:5173

## Environment Variables

```bash
VITE_API_URL=http://localhost:8000    # Backend API URL
VITE_WS_URL=ws://localhost:8000       # WebSocket URL
```

## Scripts

```bash
pnpm dev        # Start development server
pnpm build      # Build for production
pnpm preview    # Preview production build
pnpm lint       # Run ESLint
pnpm format     # Format with Prettier
```

## API Integration

The frontend connects to the backend API with:

- **Automatic retry**: 3 attempts with exponential backoff for failed requests
- **Timeout handling**: 30s default, 120s for AI requests
- **Rate limit awareness**: Respects 429 retry-after headers
- **WebSocket resilience**: Auto-reconnect with heartbeat monitoring

## Theming

The app uses CSS variables for theming, supporting both light and dark modes:

- Automatically detects system preference
- Custom colors for Council (purple) and Optimizer (green) modes
- Consistent design tokens across all components

## Current Status

**Sprint 1 Complete:**
- [x] Entry points and app structure
- [x] Type definitions
- [x] Zustand stores (chat, mode, UI)
- [x] API service with retry logic
- [x] WebSocket client with auto-reconnect
- [x] UI components (button, card, dialog, etc.)
- [x] Layout (Header, Sidebar, ModeSwitch)
- [x] Chat interface (messages, input, streaming)
- [x] Custom hooks

**Upcoming:**
- [ ] Sprint 2: Council visualization (agent cards, round timeline, consensus meter)
- [ ] Sprint 3: Optimizer visualization (task routing graph, model cards)
- [ ] Sprint 4: Error handling, animations, polish

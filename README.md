# Polyarch Synergy

**Multiple Leaders, Combined Intelligence**

A dual-mode AI system featuring anonymous council decision-making and multi-model task orchestration with full transparency into AI reasoning.

![Polyarch Synergy Interface](docs/screenshot.png)

## Overview

Polyarch Synergy operates in two modes:

1. **Council Mode**: Multiple AI models debate your question anonymously, with a leader synthesizing the best arguments into a consensus decision. Full transparency into each agent's reasoning.

2. **Optimizer Mode**: Your task is intelligently decomposed and routed to the best-suited AI models based on their strengths. See exactly which model handled what and why.

## Features

- **Transparent AI Decision-Making**: See how AI models reason, debate, and reach conclusions
- **Multi-Model Orchestration**: Leverage Claude, GPT-4, and Gemini together
- **Real-time Streaming**: Watch responses generate in real-time via WebSocket
- **Dark/Light Theme**: Automatically adapts to your system preference
- **Conversation History**: Persistent storage of all conversations
- **Cost Tracking**: Monitor API usage and costs per request

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 20+
- pnpm
- Docker (for PostgreSQL and Redis)

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/polyarch-synergy.git
cd polyarch-synergy

# Install backend dependencies
cd backend
poetry install
cp .env.example .env
# Add your API keys to .env (ANTHROPIC_API_KEY, OPENAI_API_KEY, GOOGLE_API_KEY)
cd ..

# Install frontend dependencies
cd frontend
pnpm install
cp .env.example .env
cd ..

# Start infrastructure (PostgreSQL, Redis)
docker-compose up -d

# Start backend (in one terminal)
cd backend
poetry run uvicorn app.main:app --reload

# Start frontend (in another terminal)
cd frontend
pnpm dev
```

Open http://localhost:5173 in your browser.

## Tech Stack

### Backend
- **Framework**: FastAPI (async)
- **Database**: PostgreSQL with SQLAlchemy 2.0
- **Cache**: Redis
- **AI Clients**: Anthropic, OpenAI, Google Generative AI

### Frontend
- **Framework**: React 18 + TypeScript
- **Build**: Vite 5
- **Styling**: TailwindCSS
- **State**: Zustand
- **API**: Axios + TanStack Query

## Project Structure

```
polyarch-synergy/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── config.py            # Configuration
│   │   ├── database.py          # Database setup
│   │   ├── models/              # SQLAlchemy models
│   │   ├── schemas/             # Pydantic schemas
│   │   ├── api/                 # API routes
│   │   └── services/            # Business logic
│   │       ├── ai_clients/      # AI provider integrations
│   │       ├── council/         # Council mode logic
│   │       └── optimizer/       # Optimizer mode logic
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   │   ├── components/          # React components
│   │   │   ├── chat/            # Chat interface
│   │   │   ├── council/         # Council visualization
│   │   │   ├── optimizer/       # Optimizer visualization
│   │   │   ├── layout/          # Layout components
│   │   │   └── ui/              # Base UI components
│   │   ├── hooks/               # Custom hooks
│   │   ├── services/            # API & WebSocket clients
│   │   ├── stores/              # Zustand stores
│   │   └── types/               # TypeScript types
│   └── package.json
├── docker-compose.yml
└── README.md
```

## API Endpoints

### Chat
- `POST /api/v1/chat/message` - Send a message
- `GET /api/v1/chat/conversations` - List conversations
- `GET /api/v1/chat/conversations/{id}` - Get conversation
- `DELETE /api/v1/chat/conversations/{id}` - Delete conversation
- `WS /api/v1/chat/stream` - WebSocket for streaming

### Council
- `POST /api/v1/council/execute` - Execute council deliberation
- `GET /api/v1/council/decision/{id}` - Get decision details
- `GET /api/v1/council/history/{conversation_id}` - Get council history

### Optimizer
- `POST /api/v1/optimizer/execute` - Execute optimized task
- `GET /api/v1/optimizer/routing/{id}` - Get routing details
- `GET /api/v1/optimizer/analytics` - Get usage analytics

## Environment Variables

### Backend (.env)
```bash
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/polyarch
REDIS_URL=redis://localhost:6379
ANTHROPIC_API_KEY=sk-ant-xxx
OPENAI_API_KEY=sk-xxx
GOOGLE_API_KEY=xxx
SECRET_KEY=your-secret-key
```

### Frontend (.env)
```bash
VITE_API_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000
```

## Development Status

### Completed
- [x] Backend infrastructure (FastAPI, database models, config)
- [x] Frontend chat interface with streaming
- [x] Mode switching (Council/Optimizer)
- [x] Conversation management
- [x] WebSocket with auto-reconnect
- [x] System theme support

### In Progress
- [ ] Council visualization components
- [ ] Optimizer visualization components
- [ ] AI client integrations
- [ ] Council deliberation logic
- [ ] Task routing logic

### Planned
- [ ] User authentication
- [ ] Rate limiting
- [ ] Analytics dashboard
- [ ] Export/download transcripts

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

MIT License - see LICENSE file for details.

## Acknowledgments

- Name origin: *Polyarch* (Greek: πολύ "many" + ἄρχων "ruler/leader") - Multiple leaders working in synergy

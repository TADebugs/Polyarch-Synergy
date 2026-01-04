# Polyarch Synergy

**Multiple Leaders, Combined Intelligence**

A dual-mode AI system featuring anonymous council decision-making and multi-model task orchestration.

## Quick Start

```bash
# Install dependencies
cd backend && poetry install && cd ..
cd frontend && pnpm install && cd ..

# Set up environment
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# Add your API keys to backend/.env

# Start Docker services
docker-compose up -d

# Start backend
cd backend && poetry run uvicorn app.main:app --reload

# In another terminal, start frontend
cd frontend && pnpm dev
```

## Features

- **Council Mode**: Anonymous AI agents debate and reach consensus
- **Optimizer Mode**: Smart task routing based on model strengths
- Full transparency with visualization
- Real-time chat interface

## Tech Stack

- Backend: FastAPI, SQLAlchemy, PostgreSQL
- Frontend: React, TypeScript, TailwindCSS
- AI: Anthropic Claude, OpenAI GPT-4, Google Gemini

## Documentation

See `docs/` for comprehensive guides.

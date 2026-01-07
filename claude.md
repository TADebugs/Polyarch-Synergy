# Polyarch Synergy

**Multiple Leaders, Combined Intelligence**

---

## Claude Code Context (For AI Assistants)

**Role**: Backend Integration Engineer

**What I Built**:
- Complete FastAPI backend with async support
- SQLAlchemy 2.0 data models with Alembic migrations
- Multi-provider AI client wrappers (Claude, OpenAI, Gemini)
- Council Mode service: anonymous agent debates with leader synthesis
- Optimizer Mode service: task routing, quality verification, result synthesis
- REST API endpoints + WebSocket streaming
- Full database schema for conversations, messages, decisions, and routing logs

**Current State** (as of Jan 2025):
- Backend: **Complete and functional** (v0.1.0)
- Frontend: **In progress** (another developer handling React/Vite integration)
- Next Phase: **Prompt Engineering Service**

**When Resuming Work**:
1. Check git status for any uncommitted changes
2. Review the "Next Phase" section below for planned work
3. The backend runs with: `cd backend && poetry run uvicorn app.main:app --reload`
4. API docs at: `http://localhost:8000/docs`

**Key Files I Created**:
- `backend/app/services/ai_clients/` - Multi-provider AI wrappers
- `backend/app/services/council/` - Council deliberation logic
- `backend/app/services/optimizer/` - Task routing & optimization
- `backend/app/api/` - REST endpoints
- `backend/app/models/` - Database models
- `backend/app/schemas/` - Pydantic validation

**Coordination Notes**:
- Frontend engineer is building React components that consume the API
- WebSocket endpoint (`/api/v1/ws/stream/{client_id}`) ready for streaming
- CORS configured for `http://localhost:5173` (Vite dev server)

---

### Role: Frontend Developer

**What I Built**:
- Complete React + TypeScript + Vite setup
- Chat interface components (ChatInterface, MessageBubble, MessageInput, MessageList, StreamingMessage)
- Layout system (Header, MainLayout, ModeSwitch, Sidebar)
- UI component library using shadcn/ui (avatar, badge, button, card, dialog, input, progress, scroll-area, separator, skeleton, textarea)
- State management with Zustand (chatStore, modeStore, uiStore)
- API integration layer (services/api.ts, services/websocket.ts)
- Custom hooks (useChat, useCouncil, useOptimizer, useWebSocket, useStreamingResponse)
- TypeScript types for API contracts (chat, council, optimizer)

**Current State** (as of Jan 2025):
- Core chat UI: **Complete and functional**
- Mode switching (Council/Optimizer): **Working**
- WebSocket streaming: **Integrated**
- Council visualization: **Not started** - needs React Flow implementation
- Optimizer visualization: **Not started** - needs Recharts implementation

**When Resuming Work**:
1. Run `cd frontend && pnpm install && pnpm run dev`
2. Frontend runs at `http://localhost:5175/` (or next available port)
3. Ensure backend is running at `http://localhost:8000`
4. Check for TypeScript errors: `pnpm tsc --noEmit`

**Key Files I Created**:
- `frontend/src/components/chat/` - Chat UI components
- `frontend/src/components/layout/` - App layout and navigation
- `frontend/src/components/ui/` - Reusable UI primitives (shadcn)
- `frontend/src/hooks/` - Custom React hooks for data fetching
- `frontend/src/stores/` - Zustand state stores
- `frontend/src/services/` - API client and WebSocket handler
- `frontend/src/types/` - TypeScript interfaces matching backend schemas

**Pending Tasks**:
- [ ] Council visualization with React Flow (agent nodes, deliberation rounds, consensus flow)
- [ ] Optimizer visualization with Recharts (task routing graph, model usage, timing)
- [ ] Error handling improvements
- [ ] Loading states and skeletons
- [ ] Mobile responsive design

**Known Issues**:
- Some Gemini API issues on backend affecting optimizer mode
- CORS configured for ports 5173-5176

---

## Project Overview
Polyarch Synergy is a dual-mode AI system that operates as either:
1. **Council Mode**: Anonymous AI agents debate and reach consensus with transparent decision-making
2. **Optimizer Mode**: Multi-model orchestration with adaptive task routing based on each model's strengths

**Final Product**: Web chat interface similar to ChatGPT/Claude with full transparency into AI decision-making processes and graphical visualizations of task routing.

**Name Origin**: *Polyarch* (Greek: πολύ "many" + ἄρχων "ruler/leader") - Multiple leaders working in synergy to produce intelligence greater than any single model.

---

## Current Implementation Status

### Backend (Complete)
- [x] FastAPI application with async support
- [x] SQLAlchemy 2.0 models (Conversation, Message, CouncilDecision, ModelResponse, TaskRoutingLog)
- [x] Alembic migrations configured
- [x] AI Client wrappers (Claude, OpenAI, Gemini)
- [x] Council service (agents, leader, anonymizer, orchestrator)
- [x] Optimizer service (router, monitor, synthesizer, orchestrator)
- [x] REST API endpoints (chat, council, optimizer)
- [x] WebSocket streaming support

### Frontend (In Progress - Another Dev)
- [x] React + Vite + TypeScript setup
- [x] Chat interface components (ChatInterface, MessageBubble, MessageInput, MessageList, StreamingMessage)
- [x] Layout components (Header, MainLayout, ModeSwitch, Sidebar)
- [x] UI components (shadcn/ui - avatar, badge, button, card, dialog, input, etc.)
- [x] State management (Zustand stores: chatStore, modeStore, uiStore)
- [x] API services & hooks (useChat, useCouncil, useOptimizer, useWebSocket)
- [ ] Council visualization (React Flow)
- [ ] Optimizer visualization (Recharts)
- [ ] Full integration testing

### Pending
- [ ] Prompt Engineering Service (templates, optimization)
- [ ] Advanced logic improvements
- [ ] Authentication
- [ ] Production deployment

---

## Tech Stack

### Backend (Implemented)
- **Language**: Python 3.11+
- **Framework**: FastAPI (async)
- **Database**: SQLite (dev) / PostgreSQL (production)
- **ORM**: SQLAlchemy 2.0 with async support
- **Migration**: Alembic
- **API Clients**:
  - `anthropic` - Claude Sonnet 4, Claude Haiku 3.5
  - `openai` - GPT-4o, GPT-4o-mini
  - `google-generativeai` - Gemini 1.5 Pro, Gemini 1.5 Flash

### Frontend (Configured)
- **Framework**: React 18 + TypeScript
- **Build Tool**: Vite 5.x
- **Styling**: TailwindCSS 3.x
- **State Management**: Zustand
- **API Client**: TanStack Query (React Query v5)
- **Visualization**: React Flow, Recharts, Framer Motion

---

## Available Models

| Model | Provider | Strengths | Best For |
|-------|----------|-----------|----------|
| `claude-sonnet-4-20250514` | Anthropic | reasoning, code, analysis | Complex tasks, Council Leader |
| `claude-haiku-3-5-20241022` | Anthropic | speed, cost | Simple tasks, Synthesizer role |
| `gpt-4o` | OpenAI | creativity, general | Creative tasks |
| `gpt-4o-mini` | OpenAI | speed, cost, JSON mode | Task analysis, verification |
| `gemini-1.5-pro` | Google | long context, multimodal | Analysis, pragmatic role |
| `gemini-1.5-flash` | Google | speed, cost | Quick tasks |

---

## API Endpoints (Implemented)

### Chat
```
POST   /api/v1/chat/conversations          - Create conversation
GET    /api/v1/chat/conversations          - List conversations
GET    /api/v1/chat/conversations/{id}     - Get conversation
PATCH  /api/v1/chat/conversations/{id}     - Update conversation
DELETE /api/v1/chat/conversations/{id}     - Delete conversation
GET    /api/v1/chat/conversations/{id}/messages - List messages
```

### Council
```
POST   /api/v1/council/execute             - Run council deliberation
GET    /api/v1/council/decision/{id}       - Get decision details
GET    /api/v1/council/history/{conv_id}   - Get council history
```

### Optimizer
```
POST   /api/v1/optimizer/execute           - Run optimizer
GET    /api/v1/optimizer/routing/{id}      - Get routing details
GET    /api/v1/optimizer/analytics         - Get usage analytics
```

### WebSocket
```
WS     /api/v1/ws/stream/{client_id}       - Streaming responses
```

### Utility
```
GET    /api/v1/models                      - List available models
GET    /health                             - Health check
```

---

## Project Structure (Current)

```
polyarch-synergy/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                    # FastAPI entry point
│   │   ├── config.py                  # Settings from env
│   │   ├── database.py                # Async SQLAlchemy setup
│   │   │
│   │   ├── models/                    # SQLAlchemy models
│   │   │   ├── conversation.py        ✅
│   │   │   ├── message.py             ✅
│   │   │   ├── council_decision.py    ✅
│   │   │   ├── model_response.py      ✅
│   │   │   └── task_routing.py        ✅
│   │   │
│   │   ├── schemas/                   # Pydantic schemas
│   │   │   ├── conversation.py        ✅
│   │   │   ├── message.py             ✅
│   │   │   ├── council.py             ✅
│   │   │   └── optimizer.py           ✅
│   │   │
│   │   ├── api/                       # API routes
│   │   │   ├── deps.py                ✅
│   │   │   ├── chat.py                ✅
│   │   │   ├── council.py             ✅
│   │   │   ├── optimizer.py           ✅
│   │   │   └── websocket.py           ✅
│   │   │
│   │   ├── services/
│   │   │   ├── ai_clients/
│   │   │   │   ├── base.py            ✅ Base interface
│   │   │   │   ├── claude.py          ✅ Anthropic client
│   │   │   │   ├── openai_client.py   ✅ OpenAI client
│   │   │   │   ├── gemini.py          ✅ Google client
│   │   │   │   └── factory.py         ✅ Client factory
│   │   │   │
│   │   │   ├── council/
│   │   │   │   ├── agent.py           ✅ Council agents with roles
│   │   │   │   ├── leader.py          ✅ Evaluator & synthesizer
│   │   │   │   ├── council.py         ✅ Main orchestrator
│   │   │   │   └── anonymizer.py      ✅ Response anonymization
│   │   │   │
│   │   │   ├── optimizer/
│   │   │   │   ├── router.py          ✅ Task analysis & routing
│   │   │   │   ├── monitor.py         ✅ Quality verification
│   │   │   │   ├── optimizer.py       ✅ Main orchestrator
│   │   │   │   └── synthesizer.py     ✅ Result synthesis
│   │   │   │
│   │   │   └── prompt_engineer/       ⏳ NEXT PHASE
│   │   │       ├── templates.py       ⏳ Prompt templates
│   │   │       ├── manager.py         ⏳ Template management
│   │   │       └── optimizer.py       ⏳ Prompt optimization
│   │   │
│   │   ├── core/                      ⏳ Future
│   │   │   ├── security.py
│   │   │   ├── logging.py
│   │   │   └── errors.py
│   │   │
│   │   └── utils/                     ⏳ Future
│   │
│   ├── alembic/                       ✅
│   │   ├── versions/
│   │   │   └── 846a5aa97362_initial_models.py
│   │   └── env.py
│   │
│   ├── .env                           ✅ (gitignored)
│   ├── .env.example                   ✅
│   ├── pyproject.toml                 ✅
│   └── poetry.lock                    ✅
│
├── frontend/                          🔄 In Progress (other dev)
│   ├── package.json                   ✅
│   ├── vite.config.ts                 ✅
│   ├── tailwind.config.js             ✅
│   └── src/
│       ├── App.tsx                    ✅
│       ├── main.tsx                   ✅
│       ├── components/
│       │   ├── chat/                  ✅ ChatInterface, MessageBubble, etc.
│       │   ├── layout/                ✅ Header, Sidebar, ModeSwitch
│       │   └── ui/                    ✅ shadcn components
│       ├── hooks/                     ✅ useChat, useWebSocket, etc.
│       ├── services/                  ✅ API client, WebSocket
│       ├── stores/                    ✅ Zustand stores
│       └── types/                     ✅ TypeScript types
│
├── docker-compose.yml                 ✅
├── CLAUDE.md                          ✅ (this file)
└── README.md                          ✅
```

---

## Running the Backend

```bash
cd backend

# Install dependencies
poetry install

# Set up environment
cp .env.example .env
# Edit .env with your API keys

# Run migrations
poetry run alembic upgrade head

# Start server
poetry run uvicorn app.main:app --reload

# API docs available at http://localhost:8000/docs
```

---

## Next Phase: Prompt Engineering & Logic Improvements

### 1. Prompt Template System
Create a centralized prompt management system:

```python
# backend/app/services/prompt_engineer/templates.py

COUNCIL_AGENT_TEMPLATES = {
    "analytical": {
        "v1": """You are an analytical thinker...""",
        "v2": """As a logical analyst...""",  # A/B testing
    },
    "creative": {...},
    "skeptical": {...},
    "pragmatic": {...},
    "synthesizer": {...},
}

COUNCIL_LEADER_TEMPLATES = {
    "evaluator": """...""",
    "synthesizer": """...""",
}

OPTIMIZER_TEMPLATES = {
    "task_analyzer": """...""",
    "verifier": """...""",
    "synthesizer": """...""",
}
```

### 2. Prompt Manager
```python
# backend/app/services/prompt_engineer/manager.py

class PromptManager:
    """Manages prompt templates with versioning and A/B testing."""

    def get_prompt(self, category: str, name: str, version: str = "latest") -> str:
        """Get a prompt template."""

    def register_prompt(self, category: str, name: str, template: str) -> str:
        """Register a new prompt version."""

    def get_active_version(self, category: str, name: str) -> str:
        """Get the active version for A/B testing."""
```

### 3. Logic Improvements Needed

#### Council Mode
- [ ] **Better convergence detection** - Current threshold-based, could use semantic similarity
- [ ] **Dynamic round adjustment** - Stop early if strong consensus, continue if productive disagreement
- [ ] **Agent memory** - Let agents reference their previous statements
- [ ] **Weighted voting** - Leader scores affect final synthesis weight
- [ ] **Minority opinion preservation** - Ensure dissent is captured, not just consensus

#### Optimizer Mode
- [ ] **Smarter task decomposition** - Use structured output for better parsing
- [ ] **Dependency graph optimization** - Parallelize independent subtasks better
- [ ] **Adaptive model selection** - Learn from verification scores which models work best
- [ ] **Cost-aware routing** - Budget parameter to prefer cheaper models when appropriate
- [ ] **Retry with different model** - If verification fails, try a different model

#### Cross-Cutting
- [ ] **Token counting** - Accurate token usage tracking per model
- [ ] **Rate limiting** - Handle API rate limits gracefully with backoff
- [ ] **Caching** - Cache identical prompts (Redis integration)
- [ ] **Streaming improvements** - Better partial response handling

### 4. Prompt Optimization Ideas

#### Council Agent Prompts
Current prompts are basic. Improvements:
- Add few-shot examples of good reasoning
- Include explicit instructions about anonymity
- Add meta-cognitive prompts ("Before answering, consider...")
- Role-specific knowledge injection

#### Leader Evaluation Prompts
- Structured evaluation rubrics
- Explicit criteria weighting
- Calibration examples
- Anti-bias instructions

#### Optimizer Prompts
- Better task type classification
- Structured output formatting (JSON mode where supported)
- Chain-of-thought for complex routing decisions

---

## Configuration Reference

### Environment Variables
```bash
# Database
DATABASE_URL=sqlite+aiosqlite:///./polyarch_synergy.db

# AI API Keys (required)
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...
GOOGLE_API_KEY=...

# Application
SECRET_KEY=your-secret-key
ENVIRONMENT=development
DEBUG=true

# CORS
CORS_ORIGINS=["http://localhost:5173"]

# Server
HOST=0.0.0.0
PORT=8000
```

### Council Configuration
```python
CouncilConfig(
    max_rounds=3,                    # Maximum deliberation rounds
    convergence_threshold=0.8,       # Consensus threshold (0-1)
    leader_model="claude-sonnet-4-20250514",
    agents=[
        AgentConfig(model="claude-sonnet-4-20250514", role="analytical"),
        AgentConfig(model="gpt-4o", role="creative"),
        AgentConfig(model="gpt-4o-mini", role="skeptical"),
    ]
)
```

### Optimizer Configuration
```python
OptimizerConfig(
    router_model="gpt-4o-mini",      # For task analysis
    verifier_model="gpt-4o-mini",    # For quality checks
    synthesizer_model="claude-sonnet-4-20250514",  # For final output
    enable_verification=True,
    parallel_execution=True,
)
```

---

## Database Schema

### Tables
- `conversations` - Chat sessions with mode (council/optimizer)
- `messages` - User/assistant messages with metadata
- `council_decisions` - Council results linked to messages
- `model_responses` - Individual model responses per round
- `task_routing_logs` - Optimizer routing history

### Key Relationships
```
conversations 1:N messages
messages 1:1 council_decisions (for council mode)
messages 1:1 task_routing_logs (for optimizer mode)
council_decisions 1:N model_responses
```

---

## Cost Estimates (per request)

| Mode | Models Used | Est. Tokens | Est. Cost |
|------|-------------|-------------|-----------|
| Council (3 rounds, 3 agents) | 3 agents + leader | ~15k | $0.03-0.08 |
| Optimizer (3 subtasks) | router + 3 executors + verifier + synthesizer | ~10k | $0.01-0.04 |

---

## Testing

```bash
# Run backend
cd backend
poetry run uvicorn app.main:app --reload

# Test health
curl http://localhost:8000/health

# Test council
curl -X POST http://localhost:8000/api/v1/council/execute \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the best programming language for beginners?"}'

# Test optimizer
curl -X POST http://localhost:8000/api/v1/optimizer/execute \
  -H "Content-Type: application/json" \
  -d '{"task": "Write a Python function to sort a list"}'
```

---

## Development Notes

### Adding a New Model
1. Add to `ai_clients/factory.py` MODEL_PROVIDERS
2. Create client in appropriate file (claude.py, openai_client.py, gemini.py)
3. Add MODEL_CONFIGS with capabilities
4. Update optimizer `MODEL_STRENGTHS` and `MODEL_COSTS`

### Adding a New Agent Role
1. Add role to `AgentRole` literal type in `council/agent.py`
2. Add system prompt to `ROLE_SYSTEM_PROMPTS`
3. Update default agent configs if needed

### Modifying Prompts
Current prompts are hardcoded in:
- `council/agent.py` - Agent role prompts
- `council/leader.py` - Leader evaluation prompts
- `optimizer/router.py` - Task analysis prompts
- `optimizer/monitor.py` - Verification prompts
- `optimizer/synthesizer.py` - Synthesis prompts

**Next phase**: Move all prompts to `prompt_engineer/templates.py`

---

## Changelog

### v0.1.0 (Current)
- Complete backend implementation
- Council mode with 5 agent roles
- Optimizer mode with task routing
- WebSocket streaming
- SQLite database with Alembic migrations

### v0.2.0 (Planned)
- Prompt engineering service
- Logic improvements
- Frontend integration
- PostgreSQL production setup

---

**This document is the single source of truth. Update as the project evolves.**

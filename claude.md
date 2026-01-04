# Polyarch Synergy

**Multiple Leaders, Combined Intelligence**

## Project Overview
Polyarch Synergy is a dual-mode AI system that operates as either:
1. **Council Mode**: Anonymous AI agents debate and reach consensus with transparent decision-making
2. **Optimizer Mode**: Multi-model orchestration with adaptive task routing based on each model's strengths

**Final Product**: Web chat interface similar to ChatGPT/Claude with full transparency into AI decision-making processes and graphical visualizations of task routing.

**Name Origin**: *Polyarch* (Greek: πολύ "many" + ἄρχων "ruler/leader") - Multiple leaders working in synergy to produce intelligence greater than any single model.

---

## Tech Stack

### Backend
- **Language**: Python 3.11+ (native M3 performance)
- **Framework**: FastAPI (async, modern, fast)
- **Database**: PostgreSQL (production) / SQLite (development)
- **Caching**: Redis (optional for MVP, required for production)
- **Task Queue**: Celery + Redis (for long-running operations)
- **ORM**: SQLAlchemy 2.0 with async support
- **Migration**: Alembic
- **API Clients**:
  - `anthropic` (Claude Sonnet 4.5)
  - `openai` (GPT-4o, GPT-4o-mini)
  - `google-generativeai` (Gemini Pro)
  - `cohere` (optional, for embeddings/reranking)

### Frontend
- **Framework**: React 18 + TypeScript
- **Build Tool**: Vite 5.x
- **Styling**: TailwindCSS 3.x
- **UI Components**: shadcn/ui (accessible, customizable)
- **State Management**: Zustand (lightweight, simple)
- **API Client**: TanStack Query (React Query v5)
- **Routing**: React Router v6
- **Visualization**: 
  - React Flow (task routing graphs)
  - Recharts (analytics/metrics)
  - Framer Motion (animations)
- **Markdown**: react-markdown + remark-gfm

### Development Tools
- **Package Manager (Backend)**: Poetry
- **Package Manager (Frontend)**: pnpm
- **Linting**: 
  - Backend: ruff, black, mypy
  - Frontend: ESLint, Prettier
- **Testing**:
  - Backend: pytest, pytest-asyncio
  - Frontend: Vitest, React Testing Library
- **Pre-commit**: husky + lint-staged
- **Containerization**: Docker + Docker Compose
- **CI/CD**: GitHub Actions

### Infrastructure (Production)
- **Hosting**: Railway / Render / Fly.io (backend)
- **Frontend**: Vercel / Netlify
- **Database**: Neon / Supabase (managed PostgreSQL)
- **Monitoring**: Sentry (error tracking)
- **Analytics**: PostHog / Mixpanel

---

## API Keys Required

### Already Have
- ✅ OpenAI API Key (GPT-4, GPT-4o-mini)
- ✅ Anthropic API Key (Claude Sonnet 4.5, Claude Haiku 4.5)

### Need to Acquire
- 🔲 Google AI Studio API Key (Gemini Pro) - FREE tier available
  - Get at: https://makersuite.google.com/app/apikey
  - Free tier: 60 requests/minute
  
- 🔲 Cohere API Key (Optional - for embeddings)
  - Get at: https://dashboard.cohere.com/api-keys
  - Free tier: 100 requests/minute

### Cost Estimates (Production Usage)
- **Claude Sonnet 4.5**: $3 input / $15 output per 1M tokens
- **GPT-4o**: $2.50 input / $10 output per 1M tokens  
- **GPT-4o-mini**: $0.15 input / $0.60 output per 1M tokens
- **Gemini Pro**: FREE up to limits, then $0.50/$1.50 per 1M tokens

**Estimated Monthly Cost** (500 conversations, 50k tokens each):
- Council Mode (5 models × 3 rounds): ~$150-200/month
- Optimizer Mode (smart routing): ~$75-100/month

---

## Project Structure

```
polyarch-synergy/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                    # FastAPI application entry
│   │   ├── config.py                  # Configuration management
│   │   ├── database.py                # Database setup
│   │   │
│   │   ├── models/                    # SQLAlchemy models
│   │   │   ├── __init__.py
│   │   │   ├── conversation.py
│   │   │   ├── message.py
│   │   │   ├── council_decision.py
│   │   │   ├── model_response.py
│   │   │   └── task_routing.py
│   │   │
│   │   ├── schemas/                   # Pydantic schemas
│   │   │   ├── __init__.py
│   │   │   ├── conversation.py
│   │   │   ├── message.py
│   │   │   ├── council.py
│   │   │   └── optimizer.py
│   │   │
│   │   ├── api/                       # API routes
│   │   │   ├── __init__.py
│   │   │   ├── deps.py                # Dependencies
│   │   │   ├── chat.py                # Chat endpoints
│   │   │   ├── council.py             # Council mode endpoints
│   │   │   └── optimizer.py           # Optimizer mode endpoints
│   │   │
│   │   ├── services/                  # Business logic
│   │   │   ├── __init__.py
│   │   │   ├── ai_clients/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── base.py            # Base AI client
│   │   │   │   ├── claude.py          # Anthropic client
│   │   │   │   ├── openai.py          # OpenAI client
│   │   │   │   ├── gemini.py          # Google Gemini client
│   │   │   │   └── factory.py         # Client factory
│   │   │   │
│   │   │   ├── council/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── agent.py           # Council agent
│   │   │   │   ├── leader.py          # Council leader
│   │   │   │   ├── council.py         # Main council orchestrator
│   │   │   │   └── anonymizer.py      # Response anonymization
│   │   │   │
│   │   │   ├── optimizer/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── router.py          # Task router
│   │   │   │   ├── monitor.py         # Quality monitor
│   │   │   │   ├── optimizer.py       # Main optimizer
│   │   │   │   └── synthesizer.py     # Result synthesis
│   │   │   │
│   │   │   └── prompt_engineer/
│   │   │       ├── __init__.py
│   │   │       ├── engineer.py        # Prompt generation
│   │   │       └── templates.py       # Prompt templates
│   │   │
│   │   ├── core/                      # Core utilities
│   │   │   ├── __init__.py
│   │   │   ├── security.py            # Auth & security
│   │   │   ├── logging.py             # Logging setup
│   │   │   └── errors.py              # Error handling
│   │   │
│   │   └── utils/                     # Helper functions
│   │       ├── __init__.py
│   │       ├── text_processing.py
│   │       ├── metrics.py
│   │       └── visualization.py
│   │
│   ├── alembic/                       # Database migrations
│   │   ├── versions/
│   │   └── env.py
│   │
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── conftest.py
│   │   ├── test_council.py
│   │   ├── test_optimizer.py
│   │   └── test_api.py
│   │
│   ├── .env.example
│   ├── .gitignore
│   ├── poetry.lock
│   ├── pyproject.toml
│   ├── Dockerfile
│   └── README.md
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── chat/
│   │   │   │   ├── ChatInterface.tsx
│   │   │   │   ├── MessageList.tsx
│   │   │   │   ├── MessageInput.tsx
│   │   │   │   └── MessageBubble.tsx
│   │   │   │
│   │   │   ├── council/
│   │   │   │   ├── CouncilView.tsx
│   │   │   │   ├── AgentCard.tsx
│   │   │   │   ├── LeaderCard.tsx
│   │   │   │   ├── RoundTimeline.tsx
│   │   │   │   └── ConsensusVisualization.tsx
│   │   │   │
│   │   │   ├── optimizer/
│   │   │   │   ├── OptimizerView.tsx
│   │   │   │   ├── TaskRoutingGraph.tsx
│   │   │   │   ├── ModelCard.tsx
│   │   │   │   └── VerificationPanel.tsx
│   │   │   │
│   │   │   ├── ui/                    # shadcn/ui components
│   │   │   │   ├── button.tsx
│   │   │   │   ├── card.tsx
│   │   │   │   ├── dialog.tsx
│   │   │   │   └── ... (other components)
│   │   │   │
│   │   │   └── layout/
│   │   │       ├── Header.tsx
│   │   │       ├── Sidebar.tsx
│   │   │       └── ModeSwitch.tsx
│   │   │
│   │   ├── hooks/
│   │   │   ├── useChat.ts
│   │   │   ├── useCouncil.ts
│   │   │   ├── useOptimizer.ts
│   │   │   └── useWebSocket.ts
│   │   │
│   │   ├── stores/
│   │   │   ├── chatStore.ts
│   │   │   ├── modeStore.ts
│   │   │   └── uiStore.ts
│   │   │
│   │   ├── services/
│   │   │   ├── api.ts                 # API client
│   │   │   └── websocket.ts           # WebSocket client
│   │   │
│   │   ├── types/
│   │   │   ├── chat.ts
│   │   │   ├── council.ts
│   │   │   └── optimizer.ts
│   │   │
│   │   ├── utils/
│   │   │   ├── format.ts
│   │   │   └── validation.ts
│   │   │
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   └── index.css
│   │
│   ├── public/
│   ├── .env.example
│   ├── .gitignore
│   ├── package.json
│   ├── pnpm-lock.yaml
│   ├── tsconfig.json
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   └── README.md
│
├── docker-compose.yml
├── .github/
│   └── workflows/
│       ├── backend-ci.yml
│       └── frontend-ci.yml
│
├── .gitignore
├── README.md
└── LICENSE
```

---

## Database Schema

### Conversations Table
```sql
CREATE TABLE conversations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID,  -- For future auth
    mode VARCHAR(20) NOT NULL,  -- 'council' or 'optimizer'
    title VARCHAR(255),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
```

### Messages Table
```sql
CREATE TABLE messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id UUID REFERENCES conversations(id) ON DELETE CASCADE,
    role VARCHAR(20) NOT NULL,  -- 'user' or 'assistant'
    content TEXT NOT NULL,
    metadata JSONB,  -- Store mode-specific data
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Council Decisions Table
```sql
CREATE TABLE council_decisions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    message_id UUID REFERENCES messages(id) ON DELETE CASCADE,
    leader_model VARCHAR(50),
    total_rounds INTEGER,
    final_confidence DECIMAL(3,2),
    convergence_achieved BOOLEAN,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Model Responses Table
```sql
CREATE TABLE model_responses (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    council_decision_id UUID REFERENCES council_decisions(id) ON DELETE CASCADE,
    model_name VARCHAR(50) NOT NULL,
    round_number INTEGER NOT NULL,
    is_leader BOOLEAN DEFAULT FALSE,
    original_response TEXT NOT NULL,
    anonymized_response TEXT,
    evaluation_score DECIMAL(3,2),
    token_count INTEGER,
    response_time_ms INTEGER,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Task Routing Logs Table
```sql
CREATE TABLE task_routing_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    message_id UUID REFERENCES messages(id) ON DELETE CASCADE,
    task_type VARCHAR(50),
    assigned_model VARCHAR(50),
    reasoning TEXT,
    subtasks JSONB,
    verifications JSONB,
    cost_estimate DECIMAL(10,4),
    execution_time_ms INTEGER,
    created_at TIMESTAMP DEFAULT NOW()
);
```

---

## Implementation Phases

### Phase 1: MVP - Basic Council (Week 1)
**Goal**: Get a working council with 3 models debating, CLI interface

**Tasks**:
1. Set up project structure
2. Implement AI client wrappers (Claude, GPT-4, Gemini)
3. Build basic council logic (3 agents, 2 rounds, simple leader)
4. CLI interface to test
5. Store results in SQLite

**Deliverables**:
- Working Python CLI that runs council debates
- Basic anonymization
- SQLite database with conversation history
- Unit tests

### Phase 2: API Backend (Week 2)
**Goal**: FastAPI backend with full council + optimizer modes

**Tasks**:
1. Set up FastAPI with async support
2. Implement council service with all features
3. Implement optimizer service with task routing
4. Add WebSocket support for streaming responses
5. Database migrations with Alembic
6. API documentation with OpenAPI/Swagger

**Deliverables**:
- REST API with /chat, /council, /optimizer endpoints
- WebSocket streaming
- PostgreSQL integration
- API tests with pytest

### Phase 3: Basic Frontend (Week 3)
**Goal**: Simple React chat interface

**Tasks**:
1. Set up Vite + React + TypeScript
2. Build chat interface (message list, input)
3. Connect to backend API
4. Add mode switcher
5. Display basic council/optimizer results

**Deliverables**:
- Working chat UI
- Mode switching
- Message history
- Responsive design

### Phase 4: Council Visualization (Week 4)
**Goal**: Full transparency view for council decisions

**Tasks**:
1. Build council results viewer
2. Show all agent responses (anonymized)
3. Highlight leader
4. Round-by-round timeline
5. Consensus visualization (agreement meter)
6. Export council transcript

**Deliverables**:
- CouncilView component
- Round timeline
- Agent cards showing responses
- Downloadable transcript

### Phase 5: Optimizer Visualization (Week 5)
**Goal**: Graphical task routing display

**Tasks**:
1. Implement React Flow graph
2. Show task decomposition
3. Display model assignments with reasoning
4. Show verification flow
5. Performance metrics

**Deliverables**:
- Interactive task graph
- Model cards with strengths/weaknesses
- Verification panel
- Cost/time analytics

### Phase 6: Polish & Production (Week 6)
**Goal**: Production-ready deployment

**Tasks**:
1. Add authentication (JWT)
2. Implement rate limiting
3. Add error handling & retry logic
4. Optimize performance (caching, compression)
5. Set up monitoring (Sentry)
6. Deploy backend (Railway/Render)
7. Deploy frontend (Vercel)
8. CI/CD with GitHub Actions

**Deliverables**:
- Deployed production app
- Auth system
- Monitoring dashboard
- CI/CD pipeline

---

## Key Features Implementation

### 1. Council Mode - Detailed Flow

```python
class CouncilDecision:
    """
    Multi-round anonymous debate among AI models
    """
    
    async def execute(self, question: str, config: CouncilConfig):
        # Initialize agents
        agents = [
            Agent(model="claude-sonnet-4", role="analytical"),
            Agent(model="gpt-4o", role="creative"),
            Agent(model="gemini-pro", role="pragmatic"),
            Agent(model="gpt-4o-mini", role="skeptical"),
            Agent(model="claude-sonnet-4", role="synthesizer")
        ]
        
        leader = Leader(model="claude-sonnet-4")
        
        history = []
        
        for round_num in range(config.max_rounds):
            # Round execution
            responses = await self._execute_round(
                agents=agents,
                question=question,
                history=history,
                round_num=round_num
            )
            
            # Anonymize responses
            anonymous_responses = self.anonymize(responses)
            
            # Leader evaluation
            evaluation = await leader.evaluate(
                responses=anonymous_responses,
                round_num=round_num,
                history=history
            )
            
            history.append({
                'round': round_num,
                'responses': responses,
                'evaluation': evaluation
            })
            
            # Check convergence
            if evaluation.converged:
                break
            
            # Generate feedback for next round
            feedback = await leader.generate_feedback(evaluation)
            
        # Final synthesis
        final_decision = await leader.synthesize_decision(history)
        
        return CouncilResult(
            decision=final_decision,
            history=history,
            confidence=evaluation.confidence,
            rounds_completed=round_num + 1
        )
```

### 2. Optimizer Mode - Task Routing

```python
class TaskOptimizer:
    """
    Routes tasks to best models based on strengths
    """
    
    MODEL_CAPABILITIES = {
        "claude-sonnet-4": {
            "strengths": ["reasoning", "code", "analysis", "long_context"],
            "weaknesses": ["speed", "cost"],
            "cost_per_1k": 0.003,
            "avg_response_time": 3.5
        },
        "gpt-4o": {
            "strengths": ["creativity", "general", "multimodal"],
            "weaknesses": ["verbosity", "cost"],
            "cost_per_1k": 0.0025,
            "avg_response_time": 2.8
        },
        "gpt-4o-mini": {
            "strengths": ["speed", "cost", "json_mode"],
            "weaknesses": ["complex_tasks", "depth"],
            "cost_per_1k": 0.00015,
            "avg_response_time": 1.2
        },
        "gemini-pro": {
            "strengths": ["speed", "multimodal", "free_tier"],
            "weaknesses": ["reasoning", "consistency"],
            "cost_per_1k": 0.0005,
            "avg_response_time": 1.5
        }
    }
    
    async def execute(self, task: str, config: OptimizerConfig):
        # Task analysis
        task_requirements = await self._analyze_task(task)
        
        # Route to models
        routing_plan = await self._create_routing_plan(task_requirements)
        
        # Execute with monitoring
        results = {}
        for subtask in routing_plan.subtasks:
            model = subtask.assigned_model
            
            # Execute subtask
            result = await self._execute_subtask(model, subtask)
            
            # Verify weaknesses
            verification = await self._verify_result(
                result=result,
                executor=model,
                weaknesses=self.MODEL_CAPABILITIES[model]['weaknesses']
            )
            
            results[subtask.id] = {
                'result': result,
                'verification': verification,
                'model': model
            }
        
        # Synthesize final output
        final_output = await self._synthesize(results)
        
        return OptimizerResult(
            output=final_output,
            routing_plan=routing_plan,
            results=results,
            total_cost=self._calculate_cost(results),
            total_time=self._calculate_time(results)
        )
```

### 3. Prompt Engineer Service

```python
class PromptEngineer:
    """
    Generates and optimizes prompts for council agents and leader
    """
    
    async def generate_agent_prompts(
        self, 
        num_agents: int = 5,
        diversity_level: str = "high"
    ) -> List[str]:
        """
        Generate diverse agent prompts
        """
        roles = ["analytical", "creative", "skeptical", "pragmatic", "synthesizer"]
        
        prompts = []
        for i, role in enumerate(roles[:num_agents]):
            prompt = await self._generate_role_prompt(role, diversity_level)
            prompts.append(prompt)
        
        return prompts
    
    async def generate_leader_prompt(
        self, 
        evaluation_criteria: Dict[str, float]
    ) -> str:
        """
        Generate leader evaluation prompt
        """
        criteria_str = "\n".join([
            f"- {k}: {v*100}% weight" 
            for k, v in evaluation_criteria.items()
        ])
        
        prompt = f"""
You are the Council Leader, responsible for evaluating agent arguments.

Evaluation Criteria:
{criteria_str}

Your responsibilities:
1. Identify logical inconsistencies
2. Weight arguments by reasoning quality (not frequency)
3. Detect consensus or need for further discussion
4. Remain anonymous and neutral
5. Never impose your own opinion

Provide structured feedback for each round.
"""
        return prompt
    
    async def optimize_prompts(
        self,
        test_questions: List[str],
        current_prompts: Dict[str, str],
        iterations: int = 5
    ) -> Dict[str, str]:
        """
        Iteratively optimize prompts based on performance
        """
        best_prompts = current_prompts.copy()
        best_score = 0.0
        
        for i in range(iterations):
            # Test current prompts
            results = await self._test_prompts(best_prompts, test_questions)
            
            # Calculate metrics
            metrics = self._calculate_metrics(results)
            score = self._overall_score(metrics)
            
            if score > best_score:
                best_score = score
                best_prompts = current_prompts.copy()
            
            # Generate improvements
            improvements = await self._suggest_improvements(metrics)
            current_prompts = await self._apply_improvements(
                current_prompts, 
                improvements
            )
        
        return best_prompts
```

---

## API Endpoints

### Chat Endpoints

```
POST   /api/v1/chat/message
GET    /api/v1/chat/conversations
GET    /api/v1/chat/conversations/{id}
DELETE /api/v1/chat/conversations/{id}
WS     /api/v1/chat/stream
```

### Council Endpoints

```
POST   /api/v1/council/execute
GET    /api/v1/council/decision/{id}
GET    /api/v1/council/history/{conversation_id}
POST   /api/v1/council/config
```

### Optimizer Endpoints

```
POST   /api/v1/optimizer/execute
GET    /api/v1/optimizer/routing/{id}
GET    /api/v1/optimizer/analytics
POST   /api/v1/optimizer/config
```

### Prompt Engineer Endpoints

```
POST   /api/v1/prompts/generate
POST   /api/v1/prompts/optimize
GET    /api/v1/prompts/templates
```

---

## Frontend Components Detail

### 1. Chat Interface Component
```typescript
interface ChatInterfaceProps {
  mode: 'council' | 'optimizer';
  conversationId?: string;
}

const ChatInterface: React.FC<ChatInterfaceProps> = ({ mode, conversationId }) => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [showDetails, setShowDetails] = useState(false);
  
  const sendMessage = async () => {
    // Send to appropriate endpoint based on mode
    const endpoint = mode === 'council' 
      ? '/api/v1/council/execute' 
      : '/api/v1/optimizer/execute';
    
    // Stream response via WebSocket
    const ws = new WebSocket('ws://localhost:8000/api/v1/chat/stream');
    // ... handle streaming
  };
  
  return (
    <div className="flex flex-col h-screen">
      <Header mode={mode} onModeChange={handleModeChange} />
      <MessageList messages={messages} />
      <MessageInput 
        value={input}
        onChange={setInput}
        onSend={sendMessage}
        isLoading={isLoading}
      />
      {showDetails && mode === 'council' && (
        <CouncilView decisionId={lastDecisionId} />
      )}
      {showDetails && mode === 'optimizer' && (
        <OptimizerView routingId={lastRoutingId} />
      )}
    </div>
  );
};
```

### 2. Council View Component
```typescript
interface CouncilViewProps {
  decisionId: string;
}

const CouncilView: React.FC<CouncilViewProps> = ({ decisionId }) => {
  const { data: decision } = useQuery(['council', decisionId], 
    () => api.getCouncilDecision(decisionId)
  );
  
  return (
    <Dialog>
      <DialogContent className="max-w-6xl">
        <div className="space-y-6">
          {/* Leader Card */}
          <LeaderCard 
            model={decision.leaderModel}
            finalDecision={decision.decision}
            confidence={decision.confidence}
          />
          
          {/* Round Timeline */}
          <RoundTimeline rounds={decision.history} />
          
          {/* Agent Responses */}
          <div className="grid grid-cols-2 gap-4">
            {decision.history.map((round, idx) => (
              <div key={idx}>
                <h3>Round {idx + 1}</h3>
                {round.responses.map((response, agentIdx) => (
                  <AgentCard
                    key={agentIdx}
                    agentNumber={agentIdx + 1}
                    response={response.anonymizedResponse}
                    evaluationScore={response.evaluationScore}
                  />
                ))}
              </div>
            ))}
          </div>
          
          {/* Consensus Visualization */}
          <ConsensusVisualization 
            rounds={decision.history}
            convergence={decision.convergenceAchieved}
          />
        </div>
      </DialogContent>
    </Dialog>
  );
};
```

### 3. Optimizer View Component
```typescript
interface OptimizerViewProps {
  routingId: string;
}

const OptimizerView: React.FC<OptimizerViewProps> = ({ routingId }) => {
  const { data: routing } = useQuery(['optimizer', routingId], 
    () => api.getTaskRouting(routingId)
  );
  
  // Convert routing data to React Flow nodes/edges
  const { nodes, edges } = useMemo(() => 
    convertToFlowData(routing), [routing]
  );
  
  return (
    <Dialog>
      <DialogContent className="max-w-7xl h-[80vh]">
        <div className="grid grid-cols-3 gap-4 h-full">
          {/* Task Routing Graph */}
          <div className="col-span-2">
            <ReactFlow
              nodes={nodes}
              edges={edges}
              fitView
            >
              <Background />
              <Controls />
            </ReactFlow>
          </div>
          
          {/* Details Panel */}
          <div className="space-y-4 overflow-y-auto">
            {/* Model Cards */}
            {Object.entries(routing.results).map(([taskId, result]) => (
              <ModelCard
                key={taskId}
                model={result.model}
                task={routing.subtasks.find(t => t.id === taskId)}
                result={result.result}
                verification={result.verification}
              />
            ))}
            
            {/* Performance Metrics */}
            <Card>
              <CardHeader>Performance</CardHeader>
              <CardContent>
                <div className="space-y-2">
                  <div>Total Cost: ${routing.totalCost.toFixed(4)}</div>
                  <div>Total Time: {routing.totalTime}ms</div>
                  <div>Models Used: {routing.modelsUsed.length}</div>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </DialogContent>
    </Dialog>
  );
};
```

---

## Configuration Files

### backend/.env.example
```bash
# Database
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/ai_council
# Or for development
# DATABASE_URL=sqlite+aiosqlite:///./ai_council.db

# Redis
REDIS_URL=redis://localhost:6379

# AI API Keys
ANTHROPIC_API_KEY=sk-ant-xxx
OPENAI_API_KEY=sk-xxx
GOOGLE_API_KEY=xxx
COHERE_API_KEY=xxx  # Optional

# Application
SECRET_KEY=your-secret-key-here
ENVIRONMENT=development  # development, staging, production
DEBUG=True

# CORS
CORS_ORIGINS=["http://localhost:5173"]

# Rate Limiting
RATE_LIMIT_PER_MINUTE=60

# Logging
LOG_LEVEL=INFO
```

### backend/pyproject.toml
```toml
[tool.poetry]
name = "ai-council-backend"
version = "0.1.0"
description = "AI Council & Multi-Model Orchestrator Backend"
authors = ["Tan <tan@email.com>"]

[tool.poetry.dependencies]
python = "^3.11"
fastapi = "^0.109.0"
uvicorn = {extras = ["standard"], version = "^0.27.0"}
sqlalchemy = {extras = ["asyncio"], version = "^2.0.25"}
alembic = "^1.13.1"
asyncpg = "^0.29.0"  # PostgreSQL driver
aiosqlite = "^0.19.0"  # SQLite driver for dev
pydantic = {extras = ["email"], version = "^2.5.3"}
pydantic-settings = "^2.1.0"
anthropic = "^0.18.1"
openai = "^1.10.0"
google-generativeai = "^0.3.2"
cohere = "^4.47"  # Optional
redis = {extras = ["hiredis"], version = "^5.0.1"}
celery = {extras = ["redis"], version = "^5.3.6"}
python-jose = {extras = ["cryptography"], version = "^3.3.0"}
passlib = {extras = ["bcrypt"], version = "^1.7.4"}
python-multipart = "^0.0.6"
websockets = "^12.0"
httpx = "^0.26.0"
tenacity = "^8.2.3"  # Retry logic
sentry-sdk = {extras = ["fastapi"], version = "^1.40.0"}

[tool.poetry.group.dev.dependencies]
pytest = "^7.4.4"
pytest-asyncio = "^0.23.3"
pytest-cov = "^4.1.0"
ruff = "^0.1.14"
black = "^23.12.1"
mypy = "^1.8.0"
pre-commit = "^3.6.0"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.black]
line-length = 100
target-version = ["py311"]

[tool.mypy]
python_version = "3.11"
strict = true
```

### frontend/package.json
```json
{
  "name": "polyarch-synergy-frontend",
  "version": "0.1.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview",
    "lint": "eslint . --ext ts,tsx --report-unused-disable-directives --max-warnings 0",
    "format": "prettier --write \"src/**/*.{ts,tsx,json,css}\""
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.21.3",
    "@tanstack/react-query": "^5.17.19",
    "zustand": "^4.5.0",
    "axios": "^1.6.5",
    "reactflow": "^11.10.4",
    "recharts": "^2.11.0",
    "framer-motion": "^11.0.3",
    "react-markdown": "^9.0.1",
    "remark-gfm": "^4.0.0",
    "class-variance-authority": "^0.7.0",
    "clsx": "^2.1.0",
    "tailwind-merge": "^2.2.0",
    "lucide-react": "^0.314.0",
    "@radix-ui/react-dialog": "^1.0.5",
    "@radix-ui/react-dropdown-menu": "^2.0.6",
    "@radix-ui/react-select": "^2.0.0",
    "@radix-ui/react-switch": "^1.0.3",
    "@radix-ui/react-toast": "^1.1.5"
  },
  "devDependencies": {
    "@types/react": "^18.2.48",
    "@types/react-dom": "^18.2.18",
    "@typescript-eslint/eslint-plugin": "^6.19.0",
    "@typescript-eslint/parser": "^6.19.0",
    "@vitejs/plugin-react": "^4.2.1",
    "autoprefixer": "^10.4.17",
    "eslint": "^8.56.0",
    "eslint-plugin-react-hooks": "^4.6.0",
    "eslint-plugin-react-refresh": "^0.4.5",
    "postcss": "^8.4.33",
    "prettier": "^3.2.4",
    "tailwindcss": "^3.4.1",
    "typescript": "^5.3.3",
    "vite": "^5.0.12",
    "vitest": "^1.2.1"
  }
}
```

### docker-compose.yml
```yaml
version: '3.8'

services:
  postgres:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: ai_council
      POSTGRES_PASSWORD: devpassword
      POSTGRES_DB: ai_council
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ai_council"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql+asyncpg://ai_council:devpassword@postgres:5432/ai_council
      REDIS_URL: redis://redis:6379
    env_file:
      - ./backend/.env
    volumes:
      - ./backend:/app
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

  celery:
    build:
      context: ./backend
      dockerfile: Dockerfile
    environment:
      DATABASE_URL: postgresql+asyncpg://ai_council:devpassword@postgres:5432/ai_council
      REDIS_URL: redis://redis:6379
    env_file:
      - ./backend/.env
    volumes:
      - ./backend:/app
    depends_on:
      - postgres
      - redis
    command: celery -A app.celery worker --loglevel=info

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    ports:
      - "5173:5173"
    environment:
      VITE_API_URL: http://localhost:8000
    volumes:
      - ./frontend:/app
      - /app/node_modules
    command: pnpm dev --host

volumes:
  postgres_data:
  redis_data:
```

---

## Development Setup Instructions

### Prerequisites (Mac M3 Air)
```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3.11
brew install python@3.11

# Install Poetry
curl -sSL https://install.python-poetry.org | python3 -

# Install pnpm
brew install pnpm

# Install Docker Desktop
# Download from: https://www.docker.com/products/docker-desktop/

# Install Node.js 20 (LTS)
brew install node@20
```

### Initial Setup

```bash
# Clone repository
git clone https://github.com/yourusername/ai-council.git
cd ai-council

# Backend setup
cd backend
poetry install
poetry shell

# Create .env file
cp .env.example .env
# Edit .env with your API keys

# Run database migrations
alembic upgrade head

# Start backend (development)
uvicorn app.main:app --reload

# In a new terminal - Frontend setup
cd ../frontend
pnpm install

# Create .env file
cp .env.example .env

# Start frontend
pnpm dev

# In a new terminal - Start Docker services
cd ..
docker-compose up -d postgres redis
```

### Running Tests
```bash
# Backend tests
cd backend
poetry run pytest

# Frontend tests
cd frontend
pnpm test
```

---

## Cost Optimization Strategies

### 1. Smart Model Selection
```python
COST_TIERS = {
    "cheap": ["gpt-4o-mini", "gemini-pro"],
    "medium": ["claude-sonnet-4"],
    "expensive": ["gpt-4o", "claude-opus-4"]
}

def select_model_by_budget(task_complexity: str, budget: str):
    if budget == "low":
        if task_complexity == "simple":
            return "gpt-4o-mini"
        else:
            return "gemini-pro"
    elif budget == "medium":
        return "claude-sonnet-4"
    else:
        # Use best model for each subtask
        return "auto"
```

### 2. Response Caching
```python
# Cache identical requests
@redis_cache(ttl=3600)
async def get_ai_response(model: str, prompt: str):
    return await ai_client.generate(model, prompt)
```

### 3. Token Management
```python
# Truncate long contexts intelligently
def optimize_context(messages: List[Message], max_tokens: int = 4000):
    # Keep most recent and most relevant
    recent = messages[-5:]
    
    # Summarize older messages if needed
    if total_tokens(messages) > max_tokens:
        older = messages[:-5]
        summary = summarize_conversation(older)
        return [summary] + recent
    
    return messages
```

### 4. Batch Processing
```python
# Process multiple requests in parallel
async def batch_council_decisions(questions: List[str]):
    tasks = [council.execute(q) for q in questions]
    return await asyncio.gather(*tasks)
```

---

## Performance Targets

### Response Times
- Simple chat: < 2 seconds
- Council mode (3 rounds): < 15 seconds
- Optimizer mode: < 10 seconds
- Streaming start: < 500ms

### Throughput
- Concurrent users: 100+ (with caching)
- Requests per second: 50+ (mixed load)

### Cost Per Request
- Council mode: $0.03 - $0.08
- Optimizer mode: $0.01 - $0.04
- Simple chat: $0.001 - $0.005

---

## Monitoring & Observability

### Key Metrics to Track
```python
# Response times
histogram("ai_council.response_time", 
    labels=["mode", "model"])

# Token usage
counter("ai_council.tokens_used",
    labels=["model", "type"])  # input/output

# Cost tracking
gauge("ai_council.cost_per_request",
    labels=["mode"])

# Error rates
counter("ai_council.errors",
    labels=["model", "error_type"])

# Model availability
gauge("ai_council.model_health",
    labels=["model"])
```

### Sentry Integration
```python
import sentry_sdk
from sentry_sdk.integrations.fastapi import FastApiIntegration

sentry_sdk.init(
    dsn="your-sentry-dsn",
    integrations=[FastApiIntegration()],
    traces_sample_rate=0.1,  # 10% of transactions
    profiles_sample_rate=0.1,
)
```

---

## Security Considerations

### API Key Management
- Never commit API keys to git
- Use environment variables
- Rotate keys regularly
- Use separate keys for dev/prod

### Rate Limiting
```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.post("/api/v1/chat/message")
@limiter.limit("10/minute")
async def send_message(request: Request):
    pass
```

### Input Validation
```python
from pydantic import BaseModel, validator

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str]
    
    @validator('message')
    def validate_message(cls, v):
        if len(v) > 4000:
            raise ValueError('Message too long')
        if not v.strip():
            raise ValueError('Message cannot be empty')
        return v
```

---

## Deployment Guide

### Backend Deployment (Railway)

1. **Prepare for deployment**
```bash
# Add Procfile
echo "web: uvicorn app.main:app --host 0.0.0.0 --port \$PORT" > Procfile

# Add railway.json
cat > railway.json << EOF
{
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "numReplicas": 1,
    "restartPolicyType": "ON_FAILURE"
  }
}
EOF
```

2. **Deploy**
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Link project
railway link

# Add environment variables
railway variables set ANTHROPIC_API_KEY=sk-ant-xxx
railway variables set OPENAI_API_KEY=sk-xxx
railway variables set GOOGLE_API_KEY=xxx

# Deploy
railway up
```

### Frontend Deployment (Vercel)

```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
cd frontend
vercel

# Set environment variables
vercel env add VITE_API_URL production
```

### Database (Neon)

1. Create free PostgreSQL database at https://neon.tech
2. Copy connection string
3. Update Railway environment variable: `DATABASE_URL`

---

## Maintenance & Updates

### Regular Tasks
- **Weekly**: Review error logs, check costs
- **Monthly**: Update dependencies, rotate API keys
- **Quarterly**: Performance optimization, user feedback review

### Dependency Updates
```bash
# Backend
poetry update

# Frontend
pnpm update

# Check for security issues
poetry audit
pnpm audit
```

---

## Troubleshooting

### Common Issues

**1. API Rate Limits**
```python
# Implement exponential backoff
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=4, max=10)
)
async def call_ai_api(model, prompt):
    return await client.generate(model, prompt)
```

**2. WebSocket Disconnections**
```typescript
// Auto-reconnect WebSocket
const connectWebSocket = () => {
  const ws = new WebSocket(url);
  
  ws.onclose = () => {
    setTimeout(() => connectWebSocket(), 1000);
  };
  
  return ws;
};
```

**3. Database Connection Pool Exhaustion**
```python
# Increase pool size
engine = create_async_engine(
    DATABASE_URL,
    pool_size=20,
    max_overflow=10
)
```

---

## Future Enhancements

### Phase 7+ Ideas
1. **User Authentication**
   - Social login (Google, GitHub)
   - Usage quotas per user
   - Save conversation history

2. **Advanced Features**
   - Voice input/output
   - Image analysis in optimizer mode
   - Custom model fine-tuning
   - A/B testing different council configurations

3. **Analytics Dashboard**
   - Cost breakdown by model
   - Decision quality metrics
   - User engagement analytics

4. **Mobile App**
   - React Native version
   - Offline mode
   - Push notifications

5. **Enterprise Features**
   - Multi-tenant support
   - Role-based access control
   - Audit logs
   - Custom model endpoints

---

## Success Criteria

### MVP Success (End of Week 3)
- ✅ Working council with 3+ models
- ✅ Basic optimizer with task routing
- ✅ Simple chat UI
- ✅ SQLite database persistence
- ✅ GitHub repository with README

### Production Success (End of Week 6)
- ✅ Deployed and accessible web app
- ✅ Full council transparency view
- ✅ Interactive optimizer graph
- ✅ User authentication
- ✅ Monitoring and error tracking
- ✅ < 3 second average response time
- ✅ 99% uptime

---

## Resources & Learning

### Documentation
- FastAPI: https://fastapi.tiangolo.com
- React: https://react.dev
- React Flow: https://reactflow.dev
- Anthropic API: https://docs.anthropic.com
- OpenAI API: https://platform.openai.com/docs

### Similar Projects
- LangChain: Multi-agent systems
- AutoGPT: Autonomous agents
- BabyAGI: Task-driven autonomous agent

---

## Contact & Support

For questions or issues:
1. Check GitHub Issues
2. Review API documentation
3. Check logs in Sentry
4. Contact project maintainer

---

## License

MIT License - See LICENSE file for details

---

## Changelog

### v0.1.0 (Initial Release)
- Basic council mode
- Simple optimizer mode
- CLI interface
- SQLite storage

### v0.2.0 (Web Interface)
- React frontend
- REST API
- WebSocket streaming
- PostgreSQL support

### v0.3.0 (Full Features)
- Council transparency view
- Optimizer visualization
- Authentication
- Production deployment

---

**This document should be treated as the single source of truth for the project architecture and implementation. Update it as the project evolves.**

# Polyarch Synergy

**πολύ (many) + ἄρχων (leader) = Multiple Leaders, Combined Intelligence**

<div align="center">

![Status](https://img.shields.io/badge/status-in%20development-yellow)
![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![React](https://img.shields.io/badge/react-18-blue)

*A revolutionary dual-mode AI system where multiple leaders work in synergy to produce intelligence greater than any single model.*

[Features](#features) • [Quick Start](#quick-start) • [Architecture](#architecture) • [Documentation](#documentation)

</div>

---

## 🌟 What is Polyarch Synergy?

Polyarch Synergy is a next-generation AI system that orchestrates multiple AI models (Claude, GPT-4, Gemini) to work together in two powerful modes:

### 🏛️ Council Mode
Anonymous AI agents debate and reach consensus through structured rounds of deliberation:
- **5 AI agents** with different reasoning styles debate independently
- **Anonymous Council Leader** evaluates arguments based on logic, not authority
- **Multi-round iterative refinement** until consensus is reached
- **Full transparency** - see every agent's reasoning and how the decision was made

### ⚡ Optimizer Mode
Smart task routing that assigns work to models based on their unique strengths:
- **Intelligent task decomposition** breaks complex queries into subtasks
- **Model-specific routing** assigns work based on proven capabilities
- **Weakness monitoring** where models verify each other's outputs
- **Cost optimization** uses expensive models only where needed
- **Visual task graphs** show exactly how work was distributed

---

## ✨ Features

### 🎯 For Users
- **ChatGPT-like interface** - Familiar, intuitive chat experience
- **Mode switching** - Toggle between Council and Optimizer on the fly
- **Full transparency** - Expandable views show how decisions were made
- **Cost tracking** - Know exactly how much each query costs
- **Conversation history** - All decisions saved with full context

### 🔬 For Researchers
- **Comparative analysis** - See how different models approach the same problem
- **Consensus metrics** - Track convergence rates and agreement patterns
- **Prompt engineering** - Dedicated service for optimizing agent prompts
- **Performance analytics** - Cost, speed, and quality metrics per model
- **Exportable transcripts** - Download full council deliberations

### 💼 For Developers
- **REST + WebSocket API** - Both request-response and streaming
- **Modular architecture** - Easy to add new models or services
- **PostgreSQL persistence** - Full conversation and decision history
- **Docker deployment** - One-command production setup
- **Comprehensive docs** - Every component explained

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Poetry (Python package manager)
- pnpm (Node package manager)
- Docker & Docker Compose
- API keys: Anthropic Claude, OpenAI, Google Gemini

### Automatic Setup (2 minutes)
```bash
# Run the bootstrap script
chmod +x bootstrap.sh
./bootstrap.sh

# Follow the prompts, then add your API keys
cd polyarch-synergy
nano backend/.env  # Add your API keys here
```

### Manual Setup (10 minutes)
```bash
# Create project
mkdir polyarch-synergy && cd polyarch-synergy

# Backend
cd backend
poetry install
cp .env.example .env
# Add your API keys to .env

# Frontend  
cd ../frontend
pnpm install
cp .env.example .env

# Start services
docker-compose up -d
cd backend && poetry run uvicorn app.main:app --reload  # Terminal 1
cd frontend && pnpm dev                                 # Terminal 2
```

### Access
- **Frontend**: http://localhost:5173
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

---

## 🏗️ Architecture

### System Design
```
┌─────────────────────────────────────────────────────────┐
│                   Polyarch Synergy                      │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌──────────────┐              ┌──────────────┐       │
│  │ Council Mode │              │Optimizer Mode│       │
│  │              │              │              │       │
│  │ • 5 Agents   │              │• Task Router │       │
│  │ • 1 Leader   │              │• Monitor     │       │
│  │ • 3 Rounds   │              │• Synthesizer │       │
│  │ • Anonymous  │              │• Cost Track  │       │
│  └──────────────┘              └──────────────┘       │
│         │                              │               │
│         └──────────────┬───────────────┘               │
│                        │                               │
│                ┌───────▼────────┐                      │
│                │  FastAPI Core  │                      │
│                │                │                      │
│                │ • WebSockets   │                      │
│                │ • REST API     │                      │
│                │ • PostgreSQL   │                      │
│                └────────────────┘                      │
│                        │                               │
│         ┌──────────────┼──────────────┐               │
│         │              │              │               │
│    ┌────▼───┐    ┌────▼───┐    ┌────▼───┐           │
│    │ Claude │    │ GPT-4  │    │ Gemini │           │
│    │Sonnet 4│    │   o    │    │  Pro   │           │
│    └────────┘    └────────┘    └────────┘           │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Tech Stack
- **Backend**: FastAPI, SQLAlchemy, PostgreSQL, Redis
- **Frontend**: React 18, TypeScript, TailwindCSS, React Flow
- **AI Models**: Claude Sonnet 4.5, GPT-4o, GPT-4o-mini, Gemini Pro
- **Infrastructure**: Docker, GitHub Actions, Railway/Vercel

---

## 📖 Documentation

### Essential Docs
- **[QUICKSTART.md](QUICKSTART.md)** - Fast reference cheatsheet
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Detailed bootstrap instructions
- **[docs/claude.md](docs/claude.md)** - Complete technical architecture (800+ lines)

### Key Concepts

#### Anonymous Council Decision-Making
Traditional AI systems give you one model's opinion. Polyarch Synergy gives you:
1. **5 different perspectives** from specialized agents
2. **Blind evaluation** where quality matters, not which model said it
3. **Iterative refinement** through multiple rounds of debate
4. **Explainable results** - see exactly why the council decided what it did

#### Multi-Model Orchestration
Instead of always using expensive models:
1. **Task analysis** breaks down your query
2. **Smart routing** assigns subtasks to optimal models
3. **Quality monitoring** where models check each other
4. **Cost optimization** uses GPT-4o-mini for simple parts, Claude for complex reasoning

---

## 💰 Cost Estimates

### Per Request
- **Council Mode**: $0.03 - $0.08 (5 models × 3 rounds)
- **Optimizer Mode**: $0.01 - $0.04 (smart routing)
- **Simple Chat**: $0.001 - $0.005 (single model)

### Monthly (500 conversations)
- **Heavy Council Use**: ~$150-200/month
- **Balanced Mix**: ~$75-100/month
- **Optimizer Focus**: ~$50-75/month

### Free Tier
Google Gemini Pro offers 60 requests/minute free - great for testing!

---

## 🎯 Use Cases

### 🏢 Business Decisions
- Strategy analysis with multiple perspectives
- Risk assessment from different angles
- Investment decisions with consensus building

### 📚 Research
- Literature review with specialized agents
- Hypothesis validation through debate
- Multi-disciplinary problem solving

### 💻 Development
- Code review by different models
- Architecture decisions with pros/cons
- Bug analysis from multiple approaches

### ✍️ Content Creation
- Blog posts with fact-checking
- Technical docs with quality assurance
- Creative writing with style blending

---

## 🛣️ Roadmap

### Phase 1: MVP ✅ (Week 1)
- [x] Basic council with 3 agents
- [x] CLI interface
- [x] SQLite storage

### Phase 2: API (Week 2)
- [ ] FastAPI backend
- [ ] WebSocket streaming
- [ ] PostgreSQL migration
- [ ] Council + Optimizer services

### Phase 3: Frontend (Week 3)
- [ ] React chat interface
- [ ] Mode switching
- [ ] Message history

### Phase 4: Transparency Views (Week 4)
- [ ] Council decision viewer
- [ ] Round-by-round timeline
- [ ] Agent response cards

### Phase 5: Visualizations (Week 5)
- [ ] Task routing graph
- [ ] Model performance metrics
- [ ] Cost analytics

### Phase 6: Production (Week 6)
- [ ] Authentication
- [ ] Rate limiting
- [ ] Deployment (Railway + Vercel)
- [ ] Monitoring (Sentry)

### Future
- [ ] Voice input/output
- [ ] Mobile app (React Native)
- [ ] Custom model training
- [ ] Enterprise features

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📜 License

MIT License - see [LICENSE](LICENSE) for details

---

## 🙏 Acknowledgments

- **Anthropic** - Claude API and exceptional documentation
- **OpenAI** - GPT-4 and pioneering AI research
- **Google** - Gemini Pro and free tier access
- **FastAPI** - Amazing Python web framework
- **React Flow** - Beautiful graph visualizations

---

## 📧 Contact

- **Project Creator**: Tan
- **GitHub**: [Your GitHub]
- **Email**: [Your Email]

---

## 🌟 Star History

If you find Polyarch Synergy useful, please consider giving it a star! ⭐

---

<div align="center">

**Built with ❤️ by developers who believe AI should be transparent, explainable, and collaborative**

</div>

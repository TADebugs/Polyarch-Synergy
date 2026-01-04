# 🚀 POLYARCH SYNERGY - QUICK START CHEATSHEET

## Option 1: Automatic Setup (EASIEST - 2 minutes)

```bash
# Download and run the bootstrap script
curl -o bootstrap.sh [YOUR_DOWNLOAD_LINK]
chmod +x bootstrap.sh
./bootstrap.sh

# Follow the prompts, then:
cd ~/projects/polyarch-synergy  # or wherever you installed
```

**Then add your API keys to `backend/.env` and you're ready for Claude Code!**

---

## Option 2: Manual Setup (10 minutes)

### Step 1: Create Project
```bash
mkdir -p ~/projects/polyarch-synergy
cd ~/projects/polyarch-synergy
```

### Step 2: Download Files
Download these 3 files to your project folder:
1. **claude.md** → Put in `docs/claude.md`
2. **SETUP_GUIDE.md** → Keep in root
3. **bootstrap.sh** → Keep in root (optional)

### Step 3: Copy All Config Files
Open `SETUP_GUIDE.md` and copy each config file into your project:
- `backend/pyproject.toml`
- `backend/.env.example`
- `backend/Dockerfile`
- `frontend/package.json`
- `frontend/tsconfig.json`
- `frontend/vite.config.ts`
- `frontend/tailwind.config.js`
- `docker-compose.yml`
- Root `.gitignore`
- Root `README.md`

### Step 4: Create Directory Structure
```bash
# Backend
mkdir -p backend/app/{api,models,schemas,services/{ai_clients,council,optimizer,prompt_engineer},core,utils}
mkdir -p backend/tests
mkdir -p backend/alembic/versions

# Frontend  
mkdir -p frontend/src/{components/{chat,council,optimizer,ui,layout},hooks,stores,services,types,utils}
mkdir -p frontend/public

# Other
mkdir -p docs scripts

# Create __init__.py files
find backend -type d -exec touch {}/__init__.py \;
```

### Step 5: Install Dependencies
```bash
# Backend
cd backend
poetry install
cp .env.example .env

# Frontend
cd ../frontend
pnpm install
cp .env.example .env
```

---

## What You Need Before Starting

### ✅ Prerequisites Installed
- [ ] Python 3.11+ (`python3 --version`)
- [ ] Poetry (`poetry --version`)
- [ ] pnpm (`pnpm --version`)
- [ ] Docker Desktop (running)
- [ ] VSCode with Claude Code extension

### ✅ API Keys Ready
- [ ] Anthropic API key (you have)
- [ ] OpenAI API key (you have)
- [ ] Google Gemini API key (get free at https://makersuite.google.com)

### ✅ Files in Place
- [ ] `docs/claude.md` (comprehensive guide)
- [ ] `SETUP_GUIDE.md` (bootstrap reference)
- [ ] `backend/.env` (with your API keys)
- [ ] All config files created
- [ ] Directory structure created

---

## Starting Development

### Start All Services
```bash
# Option A: Use script
./scripts/dev.sh

# Option B: Manual
docker-compose up -d                                    # Start DB/Redis
cd backend && poetry run uvicorn app.main:app --reload  # Terminal 1
cd frontend && pnpm dev                                 # Terminal 2
```

### Access Points
- Frontend: http://localhost:5173
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## Using Claude Code

Once everything is set up:

1. **Open project in VSCode**
   ```bash
   code ~/projects/polyarch-synergy
   ```

2. **Open Claude Code** (Cmd+Shift+P → "Claude Code")

3. **Start with Phase 1** - Say:
   ```
   Read docs/claude.md and implement Phase 1 (MVP - Basic Council).
   
   Start by creating app/main.py with a basic FastAPI setup that:
   - Has health check endpoint
   - Has CORS configured
   - Has basic error handling
   ```

4. **Claude Code will then**:
   - Read the comprehensive guide
   - Know the exact architecture
   - Create files one by one
   - Follow the 6-week plan

---

## Troubleshooting

### "Poetry not found"
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

### "pnpm not found"
```bash
brew install pnpm
```

### "Port 8000 already in use"
```bash
lsof -ti:8000 | xargs kill -9
```

### "Database connection failed"
```bash
docker-compose down
docker-compose up -d
```

### "API key invalid"
Check `backend/.env` - make sure:
- No spaces around `=`
- Keys are actual strings (not "your-key-here")
- No quotes around keys

---

## Cost Tracking

Keep an eye on costs:
```bash
# Add this to backend/.env for testing
OPENAI_API_KEY=sk-xxx  # Use cheaper models first
ANTHROPIC_API_KEY=sk-ant-xxx

# Start with small test questions
# Monitor usage at:
# - https://platform.openai.com/usage
# - https://console.anthropic.com/settings/usage
```

---

## Development Workflow

```
1. Claude Code creates feature
   ↓
2. Test manually in browser
   ↓
3. Run tests: cd backend && poetry run pytest
   ↓
4. Commit: git commit -m "Add feature X"
   ↓
5. Move to next phase
```

---

## Phase Checklist

### Phase 1: MVP (Week 1)
- [ ] FastAPI basic setup
- [ ] AI client wrappers
- [ ] Basic council logic (3 agents, 2 rounds)
- [ ] SQLite storage
- [ ] CLI interface

### Phase 2: API (Week 2)
- [ ] REST endpoints
- [ ] WebSocket streaming
- [ ] PostgreSQL migration
- [ ] Council service
- [ ] Optimizer service

### Phase 3: Frontend (Week 3)
- [ ] React chat interface
- [ ] Mode switcher
- [ ] Message history
- [ ] API integration

### Phase 4: Council UI (Week 4)
- [ ] Council results viewer
- [ ] Round timeline
- [ ] Agent cards
- [ ] Consensus visualization

### Phase 5: Optimizer UI (Week 5)
- [ ] Task routing graph
- [ ] Model cards
- [ ] Verification panel
- [ ] Performance metrics

### Phase 6: Production (Week 6)
- [ ] Authentication
- [ ] Rate limiting
- [ ] Error handling
- [ ] Deployment

---

## Key Files Reference

### Most Important
- `docs/claude.md` - Complete implementation guide
- `backend/app/main.py` - FastAPI entry point
- `backend/app/services/council/council.py` - Council logic
- `backend/app/services/optimizer/optimizer.py` - Optimizer logic
- `frontend/src/App.tsx` - React entry point

### When Things Break
- Check `backend/.env` - API keys correct?
- Check `docker-compose.yml` - Services running?
- Check browser console - Frontend errors?
- Check terminal - Backend errors?

---

## Emergency Contacts

- Claude.md Line 100-200: Architecture details
- Claude.md Line 300-500: Implementation examples
- SETUP_GUIDE.md: All config file contents
- GitHub Issues: Future you will thank you

---

## Success Metrics

### Week 1 Success
- ✅ Can run council via CLI
- ✅ Gets responses from all 3 models
- ✅ Leader picks final answer
- ✅ Saves to SQLite

### Week 3 Success
- ✅ Web interface works
- ✅ Can chat normally
- ✅ Can switch modes
- ✅ See loading states

### Week 6 Success
- ✅ Deployed to internet
- ✅ Friends can use it
- ✅ No crashes
- ✅ Under $10/day cost

---

**You're ready! Go build something amazing! 🚀**

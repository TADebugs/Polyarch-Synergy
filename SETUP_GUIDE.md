# Pre-Polyarch Synergy Setup Guide

## What You Need BEFORE Starting Claude Code

This document contains all the bootstrap files and setup steps you need to complete manually **before** letting Claude Code build Polyarch Synergy.

---

## Step 1: Create Project Structure

```bash
# Create main project folder
mkdir polyarch-synergy
cd polyarch-synergy

# Create basic structure
mkdir -p backend/{app,tests,alembic}
mkdir -p frontend/{src,public}
mkdir -p docs
mkdir -p scripts

# Create empty __init__.py files
touch backend/app/__init__.py
touch backend/tests/__init__.py
```

---

## Step 2: Initialize Git Repository

```bash
# Initialize git
git init

# Create .gitignore (content below)
touch .gitignore
```

**`.gitignore` content** - Copy this entire file:

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environments
venv/
ENV/
env/
.venv

# Poetry
poetry.lock

# Environment Variables
.env
.env.local
.env.*.local

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# MacOS
.DS_Store
.AppleDouble
.LSOverride

# Database
*.db
*.sqlite
*.sqlite3

# Logs
*.log
logs/

# Testing
.pytest_cache/
.coverage
htmlcov/
.tox/

# Node/Frontend
node_modules/
dist/
.cache/
.parcel-cache/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
pnpm-debug.log*

# Build outputs
*.local
.vite/

# Misc
.env.production
coverage/
.turbo
```

---

## Step 3: Backend Bootstrap Files

### 3a. `backend/pyproject.toml`

```toml
[tool.poetry]
name = "ai-council-backend"
version = "0.1.0"
description = "AI Council & Multi-Model Orchestrator Backend"
authors = ["Tan <your-email@example.com>"]
readme = "README.md"

[tool.poetry.dependencies]
python = "^3.11"
fastapi = "^0.109.0"
uvicorn = {extras = ["standard"], version = "^0.27.0"}
sqlalchemy = {extras = ["asyncio"], version = "^2.0.25"}
alembic = "^1.13.1"
asyncpg = "^0.29.0"
aiosqlite = "^0.19.0"
pydantic = {extras = ["email"], version = "^2.5.3"}
pydantic-settings = "^2.1.0"
anthropic = "^0.18.1"
openai = "^1.10.0"
google-generativeai = "^0.3.2"
redis = {extras = ["hiredis"], version = "^5.0.1"}
python-jose = {extras = ["cryptography"], version = "^3.3.0"}
passlib = {extras = ["bcrypt"], version = "^1.7.4"}
python-multipart = "^0.0.6"
websockets = "^12.0"
httpx = "^0.26.0"
tenacity = "^8.2.3"
python-dotenv = "^1.0.0"

[tool.poetry.group.dev.dependencies]
pytest = "^7.4.4"
pytest-asyncio = "^0.23.3"
pytest-cov = "^4.1.0"
ruff = "^0.1.14"
black = "^23.12.1"
mypy = "^1.8.0"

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
warn_return_any = true
warn_unused_configs = true
```

### 3b. `backend/.env.example`

```bash
# Database
DATABASE_URL=sqlite+aiosqlite:///./polyarch_synergy.db
# For production: postgresql+asyncpg://user:password@localhost:5432/ai_council

# Redis (optional for MVP)
REDIS_URL=redis://localhost:6379

# AI API Keys
ANTHROPIC_API_KEY=sk-ant-your-key-here
OPENAI_API_KEY=sk-your-key-here
GOOGLE_API_KEY=your-google-key-here

# Application
SECRET_KEY=your-secret-key-change-this-in-production
ENVIRONMENT=development
DEBUG=true

# CORS
CORS_ORIGINS=["http://localhost:5173"]

# Server
HOST=0.0.0.0
PORT=8000
```

### 3c. `backend/README.md`

```markdown
# AI Council Backend

FastAPI backend for AI Council & Multi-Model Orchestrator.

## Setup

```bash
# Install dependencies
poetry install

# Copy environment file
cp .env.example .env
# Edit .env with your API keys

# Run database migrations
alembic upgrade head

# Start development server
poetry run uvicorn app.main:app --reload
```

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
```

### 3d. `backend/Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install poetry
RUN pip install poetry

# Copy poetry files
COPY pyproject.toml poetry.lock* /app/

# Install dependencies
RUN poetry config virtualenvs.create false \
    && poetry install --no-dev --no-interaction --no-ansi

# Copy application code
COPY . /app

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## Step 4: Frontend Bootstrap Files

### 4a. `frontend/package.json`

```json
{
  "name": "ai-council-frontend",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "lint": "eslint . --ext ts,tsx --report-unused-disable-directives --max-warnings 0",
    "preview": "vite preview",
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
    "lucide-react": "^0.314.0"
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
    "vite": "^5.0.12"
  }
}
```

### 4b. `frontend/.env.example`

```bash
VITE_API_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000
```

### 4c. `frontend/tsconfig.json`

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,

    /* Bundler mode */
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "react-jsx",

    /* Linting */
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,

    /* Path aliases */
    "baseUrl": ".",
    "paths": {
      "@/*": ["./src/*"]
    }
  },
  "include": ["src"],
  "references": [{ "path": "./tsconfig.node.json" }]
}
```

### 4d. `frontend/tsconfig.node.json`

```json
{
  "compilerOptions": {
    "composite": true,
    "skipLibCheck": true,
    "module": "ESNext",
    "moduleResolution": "bundler",
    "allowSyntheticDefaultImports": true
  },
  "include": ["vite.config.ts"]
}
```

### 4e. `frontend/vite.config.ts`

```typescript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
    },
  },
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
      '/ws': {
        target: 'ws://localhost:8000',
        ws: true,
      },
    },
  },
})
```

### 4f. `frontend/tailwind.config.js`

```javascript
/** @type {import('tailwindcss').Config} */
export default {
  darkMode: ["class"],
  content: [
    './pages/**/*.{ts,tsx}',
    './components/**/*.{ts,tsx}',
    './app/**/*.{ts,tsx}',
    './src/**/*.{ts,tsx}',
  ],
  theme: {
    container: {
      center: true,
      padding: "2rem",
      screens: {
        "2xl": "1400px",
      },
    },
    extend: {
      colors: {
        border: "hsl(var(--border))",
        input: "hsl(var(--input))",
        ring: "hsl(var(--ring))",
        background: "hsl(var(--background))",
        foreground: "hsl(var(--foreground))",
        primary: {
          DEFAULT: "hsl(var(--primary))",
          foreground: "hsl(var(--primary-foreground))",
        },
        secondary: {
          DEFAULT: "hsl(var(--secondary))",
          foreground: "hsl(var(--secondary-foreground))",
        },
        destructive: {
          DEFAULT: "hsl(var(--destructive))",
          foreground: "hsl(var(--destructive-foreground))",
        },
        muted: {
          DEFAULT: "hsl(var(--muted))",
          foreground: "hsl(var(--muted-foreground))",
        },
        accent: {
          DEFAULT: "hsl(var(--accent))",
          foreground: "hsl(var(--accent-foreground))",
        },
        popover: {
          DEFAULT: "hsl(var(--popover))",
          foreground: "hsl(var(--popover-foreground))",
        },
        card: {
          DEFAULT: "hsl(var(--card))",
          foreground: "hsl(var(--card-foreground))",
        },
      },
      borderRadius: {
        lg: "var(--radius)",
        md: "calc(var(--radius) - 2px)",
        sm: "calc(var(--radius) - 4px)",
      },
      keyframes: {
        "accordion-down": {
          from: { height: 0 },
          to: { height: "var(--radix-accordion-content-height)" },
        },
        "accordion-up": {
          from: { height: "var(--radix-accordion-content-height)" },
          to: { height: 0 },
        },
      },
      animation: {
        "accordion-down": "accordion-down 0.2s ease-out",
        "accordion-up": "accordion-up 0.2s ease-out",
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
}
```

### 4g. `frontend/postcss.config.js`

```javascript
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
```

### 4h. `frontend/.eslintrc.cjs`

```javascript
module.exports = {
  root: true,
  env: { browser: true, es2020: true },
  extends: [
    'eslint:recommended',
    'plugin:@typescript-eslint/recommended',
    'plugin:react-hooks/recommended',
  ],
  ignorePatterns: ['dist', '.eslintrc.cjs'],
  parser: '@typescript-eslint/parser',
  plugins: ['react-refresh'],
  rules: {
    'react-refresh/only-export-components': [
      'warn',
      { allowConstantExport: true },
    ],
  },
}
```

### 4i. `frontend/README.md`

```markdown
# AI Council Frontend

React + TypeScript frontend for AI Council.

## Setup

```bash
# Install dependencies
pnpm install

# Copy environment file
cp .env.example .env

# Start development server
pnpm dev
```

## Build

```bash
pnpm build
pnpm preview
```
```

---

## Step 5: Docker Configuration

### 5a. `docker-compose.yml` (root level)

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

volumes:
  postgres_data:
  redis_data:
```

---

## Step 6: Utility Scripts

### 6a. `scripts/setup.sh`

```bash
#!/bin/bash

# AI Council Setup Script
# Run this after cloning the repository

set -e

echo "🚀 Setting up AI Council..."

# Check prerequisites
command -v python3 >/dev/null 2>&1 || { echo "❌ Python 3 is required but not installed."; exit 1; }
command -v poetry >/dev/null 2>&1 || { echo "❌ Poetry is required but not installed."; exit 1; }
command -v pnpm >/dev/null 2>&1 || { echo "❌ pnpm is required but not installed."; exit 1; }

# Backend setup
echo "📦 Setting up backend..."
cd backend
poetry install
cp .env.example .env
echo "✅ Backend setup complete"
echo "⚠️  Don't forget to add your API keys to backend/.env"

# Frontend setup
echo "📦 Setting up frontend..."
cd ../frontend
pnpm install
cp .env.example .env
echo "✅ Frontend setup complete"

cd ..

# Docker setup
echo "🐳 Starting Docker services..."
docker-compose up -d

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Add your API keys to backend/.env"
echo "2. Run backend: cd backend && poetry run uvicorn app.main:app --reload"
echo "3. Run frontend: cd frontend && pnpm dev"
echo "4. Visit http://localhost:5173"
```

### 6b. `scripts/dev.sh`

```bash
#!/bin/bash

# Development script - starts all services

echo "🚀 Starting AI Council development environment..."

# Start Docker services
docker-compose up -d

# Wait for services to be ready
echo "⏳ Waiting for services..."
sleep 3

# Start backend in background
echo "🔧 Starting backend..."
cd backend
poetry run uvicorn app.main:app --reload &
BACKEND_PID=$!

# Start frontend in background
echo "🎨 Starting frontend..."
cd ../frontend
pnpm dev &
FRONTEND_PID=$!

echo ""
echo "✅ Development environment running!"
echo "Backend: http://localhost:8000"
echo "Frontend: http://localhost:5173"
echo "API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all services"

# Wait for interrupt
trap "kill $BACKEND_PID $FRONTEND_PID; docker-compose down; exit" INT
wait
```

### 6c. `scripts/test.sh`

```bash
#!/bin/bash

# Run all tests

echo "🧪 Running tests..."

# Backend tests
echo "Testing backend..."
cd backend
poetry run pytest

# Frontend tests
echo "Testing frontend..."
cd ../frontend
pnpm test

echo "✅ All tests passed!"
```

Make scripts executable:
```bash
chmod +x scripts/*.sh
```

---

## Step 7: Root README

### `README.md` (root level)

```markdown
# AI Council & Multi-Model Orchestrator

A dual-mode AI system featuring anonymous council decision-making and multi-model task orchestration.

## Features

- **Council Mode**: Anonymous AI agents debate and reach consensus
- **Optimizer Mode**: Smart task routing based on model strengths
- Full transparency with visualization
- Real-time chat interface

## Quick Start

```bash
# Run setup script
./scripts/setup.sh

# Add your API keys to backend/.env
# Then start development
./scripts/dev.sh
```

## Manual Setup

### Prerequisites

- Python 3.11+
- Poetry
- pnpm
- Docker & Docker Compose

### Backend

```bash
cd backend
poetry install
cp .env.example .env
# Add your API keys to .env
poetry run uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
pnpm install
cp .env.example .env
pnpm dev
```

## Tech Stack

- **Backend**: FastAPI, SQLAlchemy, PostgreSQL
- **Frontend**: React, TypeScript, TailwindCSS
- **AI**: Anthropic Claude, OpenAI GPT-4, Google Gemini

## Documentation

See `docs/claude.md` for comprehensive implementation guide.

## License

MIT
```

---

## Step 8: Create Initial File Structure

Run this to create the full structure:

```bash
# Create all directories
mkdir -p backend/app/{api,models,schemas,services/{ai_clients,council,optimizer,prompt_engineer},core,utils}
mkdir -p backend/tests
mkdir -p backend/alembic/versions
mkdir -p frontend/src/{components/{chat,council,optimizer,ui,layout},hooks,stores,services,types,utils}
mkdir -p frontend/public
mkdir -p docs
mkdir -p scripts

# Create __init__.py files
touch backend/app/__init__.py
touch backend/app/api/__init__.py
touch backend/app/models/__init__.py
touch backend/app/schemas/__init__.py
touch backend/app/services/__init__.py
touch backend/app/services/ai_clients/__init__.py
touch backend/app/services/council/__init__.py
touch backend/app/services/optimizer/__init__.py
touch backend/app/services/prompt_engineer/__init__.py
touch backend/app/core/__init__.py
touch backend/app/utils/__init__.py
touch backend/tests/__init__.py
```

---

## Step 9: Install Dependencies

### Backend
```bash
cd backend
poetry install
```

### Frontend
```bash
cd frontend
pnpm install
```

---

## Step 10: Get API Keys

Before you start coding, get these API keys:

1. **Anthropic Claude** (you have)
   - https://console.anthropic.com/

2. **OpenAI** (you have)
   - https://platform.openai.com/api-keys

3. **Google Gemini** (FREE)
   - https://makersuite.google.com/app/apikey
   - Click "Get API key" → "Create API key in new project"

Add them to `backend/.env`:
```bash
ANTHROPIC_API_KEY=sk-ant-xxx
OPENAI_API_KEY=sk-xxx
GOOGLE_API_KEY=xxx
```

---

## Summary: What to Have Ready

### ✅ Checklist Before Claude Code

1. **Project Structure Created**
   - All directories exist
   - All __init__.py files created

2. **Config Files In Place**
   - backend/pyproject.toml
   - backend/.env.example
   - frontend/package.json
   - frontend/tsconfig.json
   - frontend/vite.config.ts
   - frontend/tailwind.config.js
   - docker-compose.yml
   - All .gitignore files

3. **Dependencies Installed**
   - Poetry dependencies (backend)
   - pnpm dependencies (frontend)

4. **API Keys Acquired**
   - Anthropic API key
   - OpenAI API key
   - Google API key

5. **Scripts Created**
   - scripts/setup.sh
   - scripts/dev.sh
   - scripts/test.sh

6. **Documentation**
   - README.md (root)
   - backend/README.md
   - frontend/README.md
   - docs/claude.md (your comprehensive guide)

### 🚀 Ready for Claude Code!

Once all the above is complete, you can start Claude Code and say:

```
"Read docs/claude.md and implement Phase 1 (MVP - Basic Council).
Start by creating app/main.py with a basic FastAPI setup."
```

Claude Code will have all the context and structure to build everything!

---

## Time Estimate

- Creating structure: 10 minutes
- Copying config files: 10 minutes
- Installing dependencies: 5 minutes
- Getting API keys: 10 minutes
- **Total: ~35 minutes of setup**

Then you're ready to let Claude Code build for 6 weeks! 🚀
```

---

**Next Steps After This Setup**:

1. Create project folder
2. Copy all these config files
3. Run `./scripts/setup.sh`
4. Add API keys to `.env`
5. Open in VSCode with Claude Code
6. Tell Claude Code: "Read docs/claude.md and start Phase 1"

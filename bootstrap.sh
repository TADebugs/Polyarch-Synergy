#!/bin/bash

# Polyarch Synergy Bootstrap Script
# This script creates the entire project structure and all bootstrap files

set -e

PROJECT_NAME="polyarch-synergy"
BOLD='\033[1m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BOLD}🚀 Polyarch Synergy Project Bootstrap${NC}"
echo ""

# Get project location
read -p "Enter project location (default: current directory '.'): " PROJECT_DIR
PROJECT_DIR=${PROJECT_DIR:-.}

# Handle special cases
if [ "$PROJECT_DIR" = "." ] || [ "$PROJECT_DIR" = "./" ]; then
    # Use current directory
    PROJECT_DIR="$(pwd)"
    USE_CURRENT_DIR=true
else
    # Expand tilde
    PROJECT_DIR="${PROJECT_DIR/#\~/$HOME}"
    USE_CURRENT_DIR=false
    
    # Create project directory
    mkdir -p "$PROJECT_DIR"
    cd "$PROJECT_DIR"
    
    if [ -d "$PROJECT_NAME" ]; then
        echo -e "${YELLOW}⚠️  Project directory already exists!${NC}"
        read -p "Delete and recreate? (y/N): " confirm
        if [ "$confirm" = "y" ] || [ "$confirm" = "Y" ]; then
            rm -rf "$PROJECT_NAME"
        else
            echo "Aborted."
            exit 1
        fi
    fi
    
    mkdir "$PROJECT_NAME"
    cd "$PROJECT_NAME"
fi

if [ "$USE_CURRENT_DIR" = "true" ]; then
    echo -e "${GREEN}✅ Using current directory: $PROJECT_DIR${NC}"
else
    echo -e "${GREEN}✅ Created project directory: $PROJECT_DIR/$PROJECT_NAME${NC}"
fi

# Create directory structure
echo "📁 Creating directory structure..."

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

echo -e "${GREEN}✅ Directory structure created${NC}"

# Create .gitignore
echo "📝 Creating .gitignore..."
cat > .gitignore << 'EOF'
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
EOF

# Backend pyproject.toml
echo "📝 Creating backend/pyproject.toml..."
cat > backend/pyproject.toml << 'EOF'
[tool.poetry]
name = "polyarch-synergy-backend"
version = "0.1.0"
description = "Polyarch Synergy Backend - Multi-Leader AI Decision System"
authors = ["Your Name <your-email@example.com>"]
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
EOF

# Backend .env.example
echo "📝 Creating backend/.env.example..."
cat > backend/.env.example << 'EOF'
# Database
DATABASE_URL=sqlite+aiosqlite:///./polyarch_synergy.db
# For production: postgresql+asyncpg://user:password@localhost:5432/polyarch_synergy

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
EOF

# Backend Dockerfile
echo "📝 Creating backend/Dockerfile..."
cat > backend/Dockerfile << 'EOF'
FROM python:3.11-slim

WORKDIR /app

RUN pip install poetry

COPY pyproject.toml poetry.lock* /app/

RUN poetry config virtualenvs.create false \
    && poetry install --no-dev --no-interaction --no-ansi

COPY . /app

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
EOF

# Backend README
echo "📝 Creating backend/README.md..."
cat > backend/README.md << 'EOF'
# AI Council Backend

FastAPI backend for AI Council & Multi-Model Orchestrator.

## Setup

```bash
poetry install
cp .env.example .env
# Edit .env with your API keys
alembic upgrade head
poetry run uvicorn app.main:app --reload
```

## API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
EOF

# Frontend package.json
echo "📝 Creating frontend/package.json..."
cat > frontend/package.json << 'EOF'
{
  "name": "polyarch-synergy-frontend",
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
    "tailwindcss-animate": "^1.0.7",
    "typescript": "^5.3.3",
    "vite": "^5.0.12"
  }
}
EOF

# Frontend .env.example
echo "📝 Creating frontend/.env.example..."
cat > frontend/.env.example << 'EOF'
VITE_API_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000
EOF

# Frontend tsconfig.json
echo "📝 Creating frontend/tsconfig.json..."
cat > frontend/tsconfig.json << 'EOF'
{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "baseUrl": ".",
    "paths": {
      "@/*": ["./src/*"]
    }
  },
  "include": ["src"],
  "references": [{ "path": "./tsconfig.node.json" }]
}
EOF

# Frontend tsconfig.node.json
echo "📝 Creating frontend/tsconfig.node.json..."
cat > frontend/tsconfig.node.json << 'EOF'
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
EOF

# Frontend vite.config.ts
echo "📝 Creating frontend/vite.config.ts..."
cat > frontend/vite.config.ts << 'EOF'
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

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
EOF

# Frontend tailwind.config.js
echo "📝 Creating frontend/tailwind.config.js..."
cat > frontend/tailwind.config.js << 'EOF'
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
    extend: {},
  },
  plugins: [require("tailwindcss-animate")],
}
EOF

# Frontend postcss.config.js
echo "📝 Creating frontend/postcss.config.js..."
cat > frontend/postcss.config.js << 'EOF'
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
EOF

# Frontend .eslintrc.cjs
echo "📝 Creating frontend/.eslintrc.cjs..."
cat > frontend/.eslintrc.cjs << 'EOF'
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
EOF

# Frontend README
echo "📝 Creating frontend/README.md..."
cat > frontend/README.md << 'EOF'
# AI Council Frontend

React + TypeScript frontend for AI Council.

## Setup

```bash
pnpm install
cp .env.example .env
pnpm dev
```

## Build

```bash
pnpm build
pnpm preview
```
EOF

# docker-compose.yml
echo "📝 Creating docker-compose.yml..."
cat > docker-compose.yml << 'EOF'
version: '3.8'

services:
  postgres:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: polyarch_synergy
      POSTGRES_PASSWORD: devpassword
      POSTGRES_DB: polyarch_synergy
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
EOF

# Root README
echo "📝 Creating README.md..."
cat > README.md << 'EOF'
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
EOF

# Scripts
echo "📝 Creating utility scripts..."

# setup.sh
cat > scripts/setup.sh << 'EOF'
#!/bin/bash
set -e

echo "🚀 Setting up Polyarch Synergy..."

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

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Add your API keys to backend/.env"
echo "2. Run backend: cd backend && poetry run uvicorn app.main:app --reload"
echo "3. Run frontend: cd frontend && pnpm dev"
echo "4. Visit http://localhost:5173"
EOF

# dev.sh
cat > scripts/dev.sh << 'EOF'
#!/bin/bash

echo "🚀 Starting Polyarch Synergy development environment..."

# Start Docker services
docker-compose up -d

# Wait for services
echo "⏳ Waiting for services..."
sleep 3

# Start backend
echo "🔧 Starting backend..."
cd backend
poetry run uvicorn app.main:app --reload &
BACKEND_PID=$!

# Start frontend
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

trap "kill $BACKEND_PID $FRONTEND_PID; docker-compose down; exit" INT
wait
EOF

chmod +x scripts/*.sh

# Initialize git
echo "📦 Initializing git repository..."
git init
git add .
git commit -m "Initial project structure"

echo ""
echo -e "${GREEN}✅ Bootstrap complete!${NC}"
echo ""
echo -e "${BOLD}Project created at: $PROJECT_DIR/$PROJECT_NAME${NC}"
echo ""
echo "Next steps:"
echo "1. cd $PROJECT_DIR/$PROJECT_NAME"
echo "2. Get your API keys:"
echo "   - Anthropic: https://console.anthropic.com/"
echo "   - OpenAI: https://platform.openai.com/api-keys"
echo "   - Google: https://makersuite.google.com/app/apikey"
echo "3. Add them to backend/.env"
echo "4. Run: ./scripts/setup.sh"
echo "5. Start coding with Claude Code!"
echo ""
echo -e "${YELLOW}💡 Pro tip: Copy your claude.md into docs/ before starting${NC}"

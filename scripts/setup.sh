#!/bin/bash
set -e

echo "🚀 Setting up Polyarch Synergy..."

# Check for required dependencies
echo "🔍 Checking dependencies..."

MISSING_DEPS=()

if ! command -v poetry &> /dev/null; then
    MISSING_DEPS+=("poetry")
fi

if ! command -v pnpm &> /dev/null; then
    MISSING_DEPS+=("pnpm")
fi

if [ ${#MISSING_DEPS[@]} -ne 0 ]; then
    echo ""
    echo "❌ Missing required dependencies: ${MISSING_DEPS[*]}"
    echo ""
    echo "Please install them using one of the following methods:"
    echo ""
    
    if [[ " ${MISSING_DEPS[@]} " =~ " poetry " ]]; then
        echo "📦 Install Poetry:"
        echo "   Option 1 (Recommended): curl -sSL https://install.python-poetry.org | python3 -"
        echo "   Option 2: pip install poetry"
        echo "   Option 3: brew install poetry"
        echo ""
    fi
    
    if [[ " ${MISSING_DEPS[@]} " =~ " pnpm " ]]; then
        echo "📦 Install pnpm:"
        echo "   Option 1 (Recommended): npm install -g pnpm"
        echo "   Option 2: brew install pnpm"
        echo "   Option 3: curl -fsSL https://get.pnpm.io/install.sh | sh -"
        echo ""
    fi
    
    echo "After installing, make sure to:"
    echo "1. Restart your terminal, or"
    echo "2. Run: source ~/.zshrc (or ~/.bashrc)"
    echo ""
    echo "Then run this script again."
    exit 1
fi

echo "✅ All dependencies found"
echo ""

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

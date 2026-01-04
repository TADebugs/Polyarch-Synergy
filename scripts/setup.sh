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

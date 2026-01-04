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

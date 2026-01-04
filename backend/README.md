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

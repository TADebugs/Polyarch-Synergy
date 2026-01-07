"""Main FastAPI application entry point."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import chat, council, optimizer, websocket
from app.config import settings

# Create FastAPI app
app = FastAPI(
    title="Polyarch Synergy API",
    description="Multi-Leader AI Decision System - Council Mode and Optimizer Mode",
    version="0.1.0",
    debug=settings.debug,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Polyarch Synergy API",
        "version": "0.1.0",
        "status": "running",
        "modes": ["council", "optimizer"],
    }


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.get("/api/v1/models")
async def list_available_models():
    """List available AI models."""
    from app.services.ai_clients import AIClientFactory

    return {
        "models": AIClientFactory.get_available_models(),
    }


# Include API routers
app.include_router(chat.router, prefix="/api/v1/chat", tags=["chat"])
app.include_router(council.router, prefix="/api/v1/council", tags=["council"])
app.include_router(optimizer.router, prefix="/api/v1/optimizer", tags=["optimizer"])
app.include_router(websocket.router, prefix="/api/v1/ws", tags=["websocket"])


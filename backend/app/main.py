from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.config import Config
from app.middleware.rate_limit import rate_limit_middleware
import os
import traceback
import logging

# Validate configuration
config_errors = Config.validate()
if config_errors:
    raise ValueError(f"Configuration errors: {'; '.join(config_errors)}")

# Create FastAPI app instance
app = FastAPI(
    title="RAG Chatbot Backend API",
    description="API for the Retrieval-Augmented Generation chatbot for Physical AI & Humanoid Robotics textbook",
    version="1.0.0"
)

# Add rate limiting middleware
app.middleware("http")(rate_limit_middleware)

# Configure CORS for Docusaurus frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
from app.api import chat, ingest, health
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(ingest.router, prefix="/api", tags=["ingest"])
app.include_router(health.router, prefix="/api", tags=["health"])

@app.get("/")
def read_root():
    return {
        "message": "RAG Chatbot Backend API",
        "description": "API for the Retrieval-Augmented Generation chatbot for Physical AI & Humanoid Robotics textbook",
        "version": "1.0.0",
        "endpoints": {
            "docs": "/docs",
            "redoc": "/redoc",
            "chat": "/api/chat",
            "ask": "/api/chat/ask",
            "ask_selected": "/api/chat/ask_selected",
            "ask_simple": "/api/chat/ask_simple",
            "health": "/api/health"
        },
        "status": "running"
    }


# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    error_details = {
        "success": False,
        "detail": "Request failed",
        "error_type": type(exc).__name__,
        "error_message": str(exc)
    }

    # Only include trace if DEBUG is enabled
    if Config.DEBUG:
        error_details["error_trace"] = traceback.format_exc()

    # Log the full traceback on the server console
    logging.error(f"Unhandled exception: {exc}\nTraceback: {traceback.format_exc()}")

    return error_details
# Physical AI & Humanoid Robotics Textbook Development Guidelines

Auto-generated from all feature plans. Last updated: 2025-12-20

## Active Technologies

Python 3.11, FastAPI, Cohere API, Qdrant Cloud, Neon Serverless Postgres, Pydantic, pytest

## Project Structure

```text
backend/
├── app/
│   ├── main.py                 # FastAPI application entry point
│   ├── api/
│   │   ├── chat.py             # Chat endpoints (ask, ask_selected)
│   │   ├── ingest.py           # Ingestion endpoints (run, health)
│   │   └── __init__.py
│   ├── services/
│   │   ├── embeddings.py       # Cohere embedding wrapper
│   │   ├── retriever.py        # Qdrant search service
│   │   ├── generator.py        # LLM generation service
│   │   ├── citations.py        # Citation formatting service
│   │   └── __init__.py
│   ├── db/
│   │   ├── connection.py       # Database connection setup
│   │   ├── models.py           # SQLAlchemy models
│   │   └── __init__.py
│   ├── ingest/
│   │   ├── ingest_docs.py      # Document ingestion pipeline
│   │   ├── chunking.py         # Text chunking logic
│   │   └── __init__.py
│   ├── schemas/
│   │   ├── chat.py             # Chat request/response schemas
│   │   ├── ingest.py           # Ingestion schemas
│   │   └── __init__.py
│   └── utils/
│       ├── auth.py             # Authentication utilities
│       ├── validation.py       # Input validation utilities
│       └── __init__.py
├── tests/
│   ├── unit/
│   ├── integration/
│   └── contract/
├── requirements.txt
├── .env.example
├── README.md
└── docker-compose.yml
```

## Commands

- `uvicorn app.main:app --reload` - Start the backend server in development mode
- `pytest tests/` - Run the complete test suite
- `python -m app.db.init` - Initialize database tables
- `pip install -r requirements.txt` - Install dependencies
- `docker-compose up --build` - Start with Docker

## Code Style

- Use Python 3.11 with type hints
- Follow PEP 8 guidelines
- Use Pydantic for request/response validation
- Implement proper error handling with meaningful messages
- Write docstrings for all public functions and classes
- Use async/await for I/O operations
- Follow FastAPI best practices for API design

## Recent Changes

- RAG Chatbot Backend: Added retrieval-augmented generation chatbot with two modes (normal Q&A and selected-text Q&A), semantic search using Qdrant, and proper citation system
- Content Ingestion: Implemented document parsing, chunking with heading preservation, and vector storage
- API Endpoints: Created RESTful endpoints for chat, ingestion, and health checks with proper validation

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->
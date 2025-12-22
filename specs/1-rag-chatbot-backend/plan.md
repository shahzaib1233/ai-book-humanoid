# Implementation Plan: RAG Chatbot Backend

**Branch**: `1-rag-chatbot-backend` | **Date**: 2025-12-20 | **Spec**: [specs/1-rag-chatbot-backend/spec.md](../1-rag-chatbot-backend/spec.md)

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a Retrieval-Augmented Generation (RAG) chatbot backend for the Physical AI & Humanoid Robotics textbook. The system will provide two modes of interaction: normal Q&A with semantic search across course content, and selected-text Q&A that answers questions based only on user-highlighted text. The backend will be built with Python using FastAPI, with content stored in Qdrant for vector search and Neon Postgres for metadata management.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: FastAPI, Cohere, Qdrant, Neon Postgres, Pydantic
**Storage**: Qdrant Cloud (vector database), Neon Serverless Postgres (metadata)
**Testing**: pytest
**Target Platform**: Linux/Windows server (backend API)
**Project Type**: Web backend API
**Performance Goals**: <5 second response time for queries, support 50+ concurrent users
**Constraints**: <200ms p95 API response time for health checks, secure handling of API keys
**Scale/Scope**: Support all 4 course modules (ROS2, Gazebo+Unity, Isaac, VLA) with proper metadata tagging

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Academic Integrity: ✅ Backend properly handles user input, retrieves relevant content from course materials, and generates responses that cite specific textbook sections using structured citations
- Technical Accuracy: ✅ System maintains proper grounding to source materials with citations, avoiding hallucination or fabrication of content through heading-aware chunking and strict retrieval constraints
- Reproducibility: ✅ Content ingestion process is deterministic and verifiable, with consistent chunking and embedding strategies documented in the data model
- Evidence-Based: ✅ All responses are grounded in actual course content with proper citations (doc_path + heading + chunk_id) as defined in the data model
- Quality Assurance: ✅ System includes proper error handling, logging, and validation to ensure reliable operation as specified in the API contracts
- Security: ✅ All API keys and database credentials are loaded from environment variables, never hardcoded, as enforced by the configuration design
- Development Workflow: ✅ All components follow Python best practices with proper testing and documentation as outlined in the project structure

## Project Structure

### Documentation (this feature)

```text
specs/1-rag-chatbot-backend/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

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

**Structure Decision**: Web backend API structure selected to isolate the RAG chatbot functionality in a dedicated `/backend` directory with proper dependency management and clear separation from the Docusaurus frontend.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Multiple database systems | Vector search requires specialized storage (Qdrant) for semantic similarity, while metadata needs relational storage (Postgres) | Single database would compromise either search performance or metadata querying capabilities |
| External API dependencies | Cohere embeddings and LLM generation provide superior quality to local models for this educational use case | Local models would require significant computational resources and expertise to maintain |
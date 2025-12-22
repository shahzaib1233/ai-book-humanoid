---
id: 1
title: rag-chatbot-backend-spec
stage: spec
date: 2025-12-20
surface: agent
model: Claude Sonnet 4.5
feature: rag-chatbot-backend
branch: 1-rag-chatbot-backend
user: Claude Code
command: /sp.specify
labels: [specification,rag,chatbot]
links:
  spec: specs/1-rag-chatbot-backend/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/1-rag-chatbot-backend/spec.md
 - specs/1-rag-chatbot-backend/checklists/requirements.md
tests:
 - no tests for spec creation
---

## Prompt

```
Component: RAG Chatbot (Python Backend in separate /backend folder)

Goal:
- Build a Retrieval-Augmented Generation (RAG) chatbot for the Docusaurus textbook (Physical AI & Humanoid Robotics).
- The chatbot must answer questions about the book content.
- It must support "answer based only on selected text" mode (user highlights text in the book UI and asks a question; the answer must use ONLY that selection, not the full corpus).
- Backend must be Python-only, cleanly isolated in /backend, and accessed by Docusaurus frontend via HTTP API.

Primary Stack (Backend):
- FastAPI (HTTP API)
- Qdrant Cloud (vector DB for embeddings + semantic search)
- Neon Serverless Postgres (metadata, chat sessions, ingestion logs)
- Cohere embeddings (for vectorization)
- Optional: Cohere LLM for generation OR any configured LLM provider (generation must be pluggable)

Frontend Integration (Docusaurus):
- Docusaurus site calls backend endpoints via fetch().
- Provide a UI widget/page for chat.
- Provide "selected text" flow: when user selects text on a page, UI sends {selected_text, question} to backend.

Core Features:
1) Ingestion
- Parse Docusaurus docs markdown (docs/ + blog/ if needed).
- Chunk text with headings preserved (chapter/module context).
- Store chunk embeddings in Qdrant.
- Store chunk metadata (doc_id, path, title, module, headings, chunk_index, text_hash) in Postgres.

2) Retrieval
- For normal Q&A: embed question -> topK chunks from Qdrant -> build grounded context -> generate answer with citations (doc path + heading + chunk id).
- For selected-text Q&A: bypass Qdrant retrieval and use ONLY selected_text as context; answer must not use outside knowledge.

3) API Endpoints (FastAPI)
- POST /api/chat/ask : {question, user_id?, session_id?, top_k?, filters?}
- POST /api/chat/ask_selected : {question, selected_text, page_url?, page_title?}
- POST /api/ingest/run : trigger ingestion (dev/admin)
- GET  /api/health : health check
- GET  /api/sources/: return citations metadata for last answer (optional)

4) Auth (Optional Bonus Compatibility)
- Keep endpoints compatible with later integration of Better Auth on frontend.
- For now support anonymous sessions but accept optional user_id token header.

5) Constraints / Non-Functional Requirements
- Keys must be loaded from environment variables (.env), never hardcoded.
- Clean repo structure: /backend contains all backend code, its own requirements.txt and README.
- Production-ready basics: CORS config for Docusaurus domain, request validation (Pydantic), error handling, logging.
- Deterministic grounding: return citations + confidence notes if retrieval is weak.

Acceptance Criteria:
- Backend runs locally: uvicorn app.main:app
- Frontend (Docusaurus) can call /api/chat/ask and show responses.
- Selected text mode works and does not use global corpus.
- Ingestion indexes all 4 course modules as separate logical sections (Module 1 ROS2, Module 2 Gazebo+Unity, Module 3 Isaac, Module 4 VLA) with metadata tags for module filtering.
- Qdrant contains embeddings; Postgres contains
```

## Response snapshot

Created comprehensive specification for RAG Chatbot Backend feature including user scenarios, functional requirements, key entities, and success criteria. The specification covers the core functionality of a retrieval-augmented generation chatbot for the Physical AI & Humanoid Robotics textbook, supporting both general Q&A and selected text Q&A modes.

## Outcome

- ✅ Impact: Created complete feature specification for RAG chatbot backend
- 🧪 Tests: no tests for spec creation
- 📁 Files: specs/1-rag-chatbot-backend/spec.md, specs/1-rag-chatbot-backend/checklists/requirements.md
- 🔁 Next prompts: /sp.plan to create implementation plan
- 🧠 Reflection: Specification successfully created with technology-agnostic requirements and clear user scenarios

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create implementation plan with /sp.plan
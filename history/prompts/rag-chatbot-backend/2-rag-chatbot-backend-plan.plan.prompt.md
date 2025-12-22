---
id: 2
title: rag-chatbot-backend-plan
stage: plan
date: 2025-12-20
surface: agent
model: Claude Sonnet 4.5
feature: rag-chatbot-backend
branch: 1-rag-chatbot-backend
user: Claude Code
command: /sp.plan
labels: [planning,architecture,rag,chatbot]
links:
  spec: specs/1-rag-chatbot-backend/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/1-rag-chatbot-backend/plan.md
 - specs/1-rag-chatbot-backend/research.md
 - specs/1-rag-chatbot-backend/data-model.md
 - specs/1-rag-chatbot-backend/quickstart.md
 - specs/1-rag-chatbot-backend/contracts/openapi.yaml
 - .specify/memory/agent-context.md
tests:
 - no tests for plan creation
---

## Prompt

```
Create:
- Architecture sketch (end-to-end data flow)
- Folder structure and section structure
- Research approach (minimal; focus on implementation correctness)
- Quality validation (grounding, citations, selection-only constraint)
Decisions needing documentation: list key choices with options/tradeoffs.
Testing strategy: checks mapped to acceptance criteria.

Technical details:
- Python-only backend in /backend (isolated dependency management)
- Environment-based secrets (.env), never committed
- Cohere for embeddings, Qdrant for vectors, Neon Postgres for metadata
- Phases: Setup → Ingest → Retrieve → Generate → Frontend Integration → Validation → Deploy

Architecture Sketch (Data Flow):
1) Ingestion Pipeline
- Scan Docusaurus markdown files (docs/**.md, **.mdx)
- Extract text + headings + module mapping
- Chunking strategy: heading-aware chunks (e.g., 400–900 tokens) with overlap
- For each chunk:
  - create embedding (Cohere)
  - upsert to Qdrant with payload metadata (doc_path, title, module, headings, chunk_index, text_hash)
  - insert metadata row in Postgres (chunk_id, qdrant_point_id, doc refs)

2) Query Pipeline (Normal)
- Embed question (Cohere)
- Qdrant search top_k with optional module filter
- Build context from chunks + citations
- Generate answer (LLM) with strict grounding rules:
  - Use retrieved chunks only
  - Provide citations (doc_path + headings + chunk_id)
  - If insufficient context, say so and ask user to refine

3) Query Pipeline (Selected Text Mode)
- Do NOT use Qdrant retrieval
- Context = selected_text only
- Generate answer constrained to selection; if selection lacks info, say "not in selection"

Folder Structure (Repo Root):
- /docs (Docusaurus)
- /src (Docusaurus)
- /backend
  - /app
    - main.py (FastAPI)
    - api/ (routers)
    - services/
      - embeddings.py (Cohere embed wrapper)
      - retriever.py (Qdrant query)
      - generator.py (LLM wrapper)
      - citations.py
    - db/
      - neon.py (connection)
      - models.sql or migrations/
    - ingest/
      - ingest_docs.py (scan + parse + chunk + index)
      - chunking.py
  - requirements.txt
  - .env.example
  - README.md

Decisions Needing Documentation:
1) Chunking approach
- Option A: fixed-size chunking (simple)
- Option B: heading-aware chunking (better citations, less hallucination) ← choose B

2) Generation Provider
- Option A: Cohere generate (single-provider)
- Option B: pluggable generator interface (Cohere/OpenAI/local) ← choose B for flexibility

3) Citation format
- Option A: inline markdown footnotes
- Option B: structured citations object + UI render ← choose B

4) Selected text enforcement
- Option A: prompt-only constraint (risk)
- Option B: hard constraint: bypass retrieval + context=selected_text only ← choose B

Testing Strategy:
- Unit tests:
  - chunking preserves headings and module tags
  - selected-text endpoint never calls retriever
- Integration tests:
  - ingest -> Qdrant count increases
  - ask -> returns answer + >=1 citation
  - ask_selected -> answer references only selection
- Manual validation:
  - Ask module-specific questions and confirm citations point to correct module pages
  - Ask out-of-scope question → must respond with "not enough info in book"
- Frontend tests:
  - Docusaurus can fetch backend; CORS works; selection UI sends payload correctly

Quality Validation:
- Grounding checklist per response:
  - Has citations?
  - Any claim unsupported by retrieved text?
  - If low confidence → explicit uncertainty
- Plagiarism: no copy-paste from sources without citation (book-level), chatbot: always cite retrieved text

Phases:
1) Setup (env vars, Qdrant collection, Neon schema)
2) Ingest (parse, chunk, embed, upsert)
3) Retrieve (Qdrant search + filters)
4) Generate (grounded prompt + citations)
5) Frontend integration (chat UI + selected text UI)
6) Validation (tests + manual)
7) Deploy (backend + GitHub Pages/Vercel frontend)
```

## Response snapshot

Created comprehensive implementation plan for RAG Chatbot Backend including:
- Technical context with language, dependencies, and constraints
- Validated constitution check with academic integrity requirements
- Detailed project structure for both documentation and source code
- Research document with key decisions (chunking approach, generation provider, citation format, selected text enforcement)
- Data model defining all entities and relationships
- Quickstart guide with setup and usage instructions
- OpenAPI contract specification for all endpoints
- Updated agent context with relevant technologies and commands

## Outcome

- ✅ Impact: Complete implementation plan created with all required artifacts
- 🧪 Tests: no tests for plan creation
- 📁 Files: specs/1-rag-chatbot-backend/plan.md, research.md, data-model.md, quickstart.md, contracts/openapi.yaml, .specify/memory/agent-context.md
- 🔁 Next prompts: /sp.tasks to generate implementation tasks
- 🧠 Reflection: Implementation plan successfully created with all required components and validated against project constitution

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Generate implementation tasks with /sp.tasks
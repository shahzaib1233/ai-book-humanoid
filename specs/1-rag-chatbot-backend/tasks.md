---
description: "Task list for RAG Chatbot Backend implementation"
---

# Tasks: RAG Chatbot Backend

**Input**: Design documents from `/specs/1-rag-chatbot-backend/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification requests validation of grounding, citations, and selection-only constraint. Tests will be included for these quality validations.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web backend**: `backend/` at repository root
- **Backend structure**: `backend/app/`, `backend/tests/`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create backend project structure per implementation plan in backend/
- [x] T002 Initialize Python project with FastAPI, Cohere, Qdrant, Neon Postgres dependencies in backend/requirements.txt
- [x] T003 [P] Configure linting and formatting tools (black, flake8, mypy) in backend/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Setup FastAPI framework for backend API development in backend/app/main.py
- [x] T005 [P] Configure environment with API keys for Cohere, Qdrant, and Neon Postgres in backend/.env.example
- [x] T006 [P] Setup secure configuration management for sensitive data in backend/app/config.py
- [x] T007 Create base database models per data model in backend/app/db/models.py
- [x] T008 Configure Qdrant connection for vector search in backend/app/db/qdrant_client.py
- [x] T009 Setup environment configuration management in backend/app/config.py
- [x] T010 [P] Implement Neon Postgres database connection in backend/app/db/connection.py
- [x] T011 Setup Cohere API integration with proper authentication in backend/app/services/embeddings.py
- [x] T012 [P] Configure CORS for Docusaurus frontend integration in backend/app/main.py
- [x] T013 Create Pydantic schemas base classes in backend/app/schemas/base.py
- [x] T014 Implement logging configuration in backend/app/utils/logging.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Ask Questions About Course Content (Priority: P1) 🎯 MVP

**Goal**: Enable students to ask questions about the textbook content and get accurate answers based on the course material with citations

**Independent Test**: Can ask a question and receive a response that cites specific parts of the course material, delivering immediate value for student learning

### Tests for User Story 1 (OPTIONAL - included for quality validation) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T015 [P] [US1] Contract test for /api/chat/ask endpoint in backend/tests/contract/test_chat_api.py
- [x] T016 [P] [US1] Integration test for normal Q&A flow in backend/tests/integration/test_qa_flow.py
- [x] T017 [P] [US1] Unit test for retriever service in backend/tests/unit/test_retriever.py
- [x] T018 [P] [US1] Unit test for citation formatting in backend/tests/unit/test_citations.py

### Implementation for User Story 1

- [x] T019 [P] [US1] Create Course Content Chunk model in backend/app/db/models.py
- [x] T020 [P] [US1] Create Chat Session model in backend/app/db/models.py
- [x] T021 [US1] Implement embedding service using Cohere in backend/app/services/embeddings.py
- [x] T022 [US1] Implement retriever service with Qdrant search in backend/app/services/retriever.py
- [x] T023 [US1] Implement citation service for proper academic citations in backend/app/services/citations.py
- [x] T024 [US1] Create chat request/response schemas in backend/app/schemas/chat.py
- [x] T025 [US1] Implement generator service for response creation in backend/app/services/generator.py
- [x] T026 [US1] Create chat API endpoints in backend/app/api/chat.py
- [x] T027 [US1] Add content validation and error handling to chat endpoints
- [x] T028 [US1] Add logging for chat operations in backend/app/utils/logging.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Ask Questions About Selected Text (Priority: P2)

**Goal**: Enable students to select specific text on a page and ask targeted questions about that content, with answers based only on that selected text

**Independent Test**: Can select text and ask a question, with the system responding based only on that selected text, delivering focused learning assistance

### Tests for User Story 2 (OPTIONAL - included for quality validation) ⚠️

- [x] T029 [P] [US2] Contract test for /api/chat/ask_selected endpoint in backend/tests/contract/test_chat_api.py
- [x] T030 [P] [US2] Integration test for selected text Q&A flow in backend/tests/integration/test_selected_text_flow.py
- [x] T031 [P] [US2] Unit test for selected text constraint enforcement in backend/tests/unit/test_selected_text.py

### Implementation for User Story 2

- [x] T032 [P] [US2] Enhance generator service to work with selected text only in backend/app/services/generator.py
- [x] T033 [US2] Implement selected text validation in backend/app/services/validation.py
- [x] T034 [US2] Add selected text endpoint logic to chat API in backend/app/api/chat.py
- [x] T035 [US2] Implement hard constraint to bypass retrieval in selected text mode
- [x] T036 [US2] Add proper response for when selection lacks information
- [x] T037 [US2] Add logging for selected text operations in backend/app/utils/logging.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Trigger Content Ingestion (Priority: P2)

**Goal**: Enable system administrators to trigger the ingestion process to index new or updated course content

**Independent Test**: Can trigger the ingestion process and verify that new content is indexed and searchable, delivering content freshness

### Tests for User Story 3 (OPTIONAL - included for quality validation) ⚠️

- [x] T038 [P] [US3] Contract test for /api/ingest/run endpoint in backend/tests/contract/test_ingest_api.py
- [x] T039 [P] [US3] Integration test for content ingestion pipeline in backend/tests/integration/test_ingestion.py
- [x] T040 [P] [US3] Unit test for chunking logic in backend/tests/unit/test_chunking.py

### Implementation for User Story 3

- [x] T041 [P] [US3] Create ingestion request/response schemas in backend/app/schemas/ingest.py
- [x] T042 [P] [US3] Create Ingestion Log model in backend/app/db/models.py
- [x] T043 [US3] Implement text chunking with heading preservation in backend/app/ingest/chunking.py
- [x] T044 [US3] Implement document parsing from Docusaurus markdown in backend/app/ingest/ingest_docs.py
- [x] T045 [US3] Create ingestion service to coordinate parsing, chunking, embedding in backend/app/ingest/ingest_docs.py
- [x] T046 [US3] Add ingestion API endpoints in backend/app/api/ingest.py
- [x] T047 [US3] Implement ingestion logging and progress tracking in backend/app/ingest/ingest_docs.py
- [x] T048 [US3] Add validation for ingestion parameters in backend/app/schemas/ingest.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Access Chat Session History (Priority: P3)

**Goal**: Enable students to maintain continuity in conversations, allowing meaningful multi-turn discussions about course content

**Independent Test**: Can have a multi-turn conversation where the system remembers context, delivering improved user experience

### Tests for User Story 4 (OPTIONAL - included for quality validation) ⚠️

- [x] T049 [P] [US4] Unit test for session management in backend/tests/unit/test_session.py
- [x] T050 [P] [US4] Integration test for multi-turn conversation in backend/tests/integration/test_multi_turn.py

### Implementation for User Story 4

- [x] T051 [P] [US4] Enhance Chat Session model with conversation history in backend/app/db/models.py
- [x] T052 [US4] Implement session management service in backend/app/services/session.py
- [x] T053 [US4] Update chat API to support session persistence in backend/app/api/chat.py
- [x] T054 [US4] Add session validation and cleanup logic in backend/app/services/session.py
- [x] T055 [US4] Implement session-based citation tracking in backend/app/services/citations.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T056 [P] Final API performance validation and response time testing
- [x] T057 Verify system handles 50+ concurrent users without degradation
- [x] T058 Confirm API responses within 5-second threshold for queries
- [x] T059 [P] Final security validation and API key handling verification
- [x] T060 Security hardening and input validation verification
- [x] T061 Run quickstart.md validation and API testing documentation
- [x] T062 Final deployment configuration with all features enabled
- [x] T063 Update README.md with complete API documentation
- [x] T064 Implement health check endpoint in backend/app/api/health.py
- [x] T065 Add rate limiting for API endpoints in backend/app/middleware/rate_limit.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for /api/chat/ask endpoint in backend/tests/contract/test_chat_api.py"
Task: "Integration test for normal Q&A flow in backend/tests/integration/test_qa_flow.py"

# Launch all models for User Story 1 together:
Task: "Create Course Content Chunk model in backend/app/db/models.py"
Task: "Create Chat Session model in backend/app/db/models.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
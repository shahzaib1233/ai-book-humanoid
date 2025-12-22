# Feature Specification: RAG Chatbot Backend

**Feature Branch**: `1-rag-chatbot-backend`
**Created**: 2025-12-20
**Status**: Draft
**Input**: User description: "Component: RAG Chatbot Backend

Goal:
- Build a Retrieval-Augmented Generation (RAG) chatbot for the textbook (Physical AI & Humanoid Robotics).
- The chatbot must answer questions about the book content.
- It must support "answer based only on selected text" mode (user highlights text in the book UI and asks a question; the answer must use ONLY that selection, not the full corpus).
- Backend must be cleanly isolated and accessed by frontend via HTTP API.

Core Features:
1) Ingestion
- Parse documentation markdown (docs/ + blog/ if needed).
- Chunk text with headings preserved (chapter/module context).
- Store content representations in a database for semantic search.
- Store chunk metadata (doc_id, path, title, module, headings, chunk_index, text_hash) in a database.

2) Retrieval
- For normal Q&A: process question -> retrieve relevant content -> build grounded context -> generate answer with citations (doc path + heading + chunk id).
- For selected-text Q&A: bypass content retrieval and use ONLY selected_text as context; answer must not use outside knowledge.

3) API Endpoints
- POST /api/chat/ask : {question, user_id?, session_id?, top_k?, filters?}
- POST /api/chat/ask_selected : {question, selected_text, page_url?, page_title?}
- POST /api/ingest/run : trigger ingestion (dev/admin)
- GET  /api/health : health check
- GET  /api/sources/: return citations metadata for last answer (optional)

4) Auth (Optional Bonus Compatibility)
- Keep endpoints compatible with later integration of authentication on frontend.
- For now support anonymous sessions but accept optional user_id token header.

5) Constraints / Non-Functional Requirements
- Keys must be loaded from environment variables, never hardcoded.
- Clean repo structure: backend contains all backend code with its own requirements and documentation.
- Production-ready basics: CORS config for frontend domain, request validation, error handling, logging.
- Deterministic grounding: return citations + confidence notes if retrieval is weak.

Acceptance Criteria:
- Backend runs locally and serves API requests
- Frontend can call /api/chat/ask and show responses.
- Selected text mode works and does not use global corpus.
- Ingestion indexes all 4 course modules as separate logical sections (Module 1 ROS2, Module 2 Gazebo+Unity, Module 3 Isaac, Module 4 VLA) with metadata tags for module filtering.
- Content is properly indexed and searchable."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Ask Questions About Course Content (Priority: P1)

As a student studying Physical AI & Humanoid Robotics, I want to ask questions about the textbook content and get accurate answers based on the course material, so that I can better understand complex concepts.

**Why this priority**: This is the core functionality of the chatbot - enabling students to interact with the course content and get relevant answers.

**Independent Test**: Can be fully tested by asking a question and receiving a response that cites specific parts of the course material, delivering immediate value for student learning.

**Acceptance Scenarios**:

1. **Given** the chatbot has access to course content, **When** a student asks a question about a concept, **Then** the system responds with an answer based on the course material with citations to specific chapters/pages.

2. **Given** the chatbot is operational, **When** a student asks a question that requires understanding multiple concepts, **Then** the system synthesizes information from relevant course materials to provide a comprehensive answer.

---

### User Story 2 - Ask Questions About Selected Text (Priority: P2)

As a student reading the course material, I want to select specific text on a page and ask targeted questions about that content, so that I can get focused answers without the system pulling from unrelated parts of the course.

**Why this priority**: This provides a more granular interaction model that enhances the learning experience by allowing contextual questioning.

**Independent Test**: Can be fully tested by selecting text and asking a question, with the system responding based only on that selected text, delivering focused learning assistance.

**Acceptance Scenarios**:

1. **Given** a student has selected text on a course page, **When** they ask a question about that selection, **Then** the system responds using only that selected text as context, not drawing from the broader corpus.

2. **Given** a student has selected text containing specific terminology, **When** they ask for clarification, **Then** the system explains using context from the selected text only.

---

### User Story 3 - Trigger Content Ingestion (Priority: P2)

As a system administrator or content manager, I want to trigger the ingestion process to index new or updated course content, so that the chatbot has access to the most current material.

**Why this priority**: Ensures the system stays current with course content changes, maintaining accuracy of responses.

**Independent Test**: Can be fully tested by triggering the ingestion process and verifying that new content is indexed and searchable, delivering content freshness.

**Acceptance Scenarios**:

1. **Given** new course content has been added to the documentation, **When** the ingestion process is triggered, **Then** the new content is parsed, chunked, and stored in the vector database for retrieval.

2. **Given** course content has been updated, **When** the ingestion process is triggered, **Then** the system updates the indexed content appropriately.

---

### User Story 4 - Access Chat Session History (Priority: P3)

As a student using the chatbot, I want to maintain continuity in my conversations, so that I can have meaningful multi-turn discussions about course content.

**Why this priority**: Enhances the conversational experience and enables deeper exploration of topics.

**Independent Test**: Can be fully tested by having a multi-turn conversation where the system remembers context, delivering improved user experience.

**Acceptance Scenarios**:

1. **Given** a student is engaged in a conversation, **When** they ask follow-up questions, **Then** the system maintains context from previous exchanges in the session.

2. **Given** a student returns to a previous session, **When** they continue the conversation, **Then** the system can reference previous discussion points appropriately.

---

### Edge Cases

- What happens when the selected text is empty or contains only whitespace?
- How does the system handle questions that are too broad or ambiguous for the course content?
- What occurs when the vector database is temporarily unavailable during retrieval?
- How does the system respond when asked questions completely unrelated to the course material?
- What happens when the ingestion process encounters malformed markdown files?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a chat endpoint that accepts questions and returns answers based on course content
- **FR-002**: System MUST support a "selected text" mode where answers are generated using only the provided text snippet
- **FR-003**: System MUST parse and index documentation markdown files for retrieval
- **FR-004**: System MUST chunk course content while preserving heading hierarchy and context
- **FR-005**: System MUST store content representations in a database for semantic search
- **FR-006**: System MUST store content metadata in a database for citation and filtering
- **FR-007**: System MUST return citations with each answer indicating the source document and section
- **FR-008**: System MUST provide an ingestion endpoint to trigger content indexing
- **FR-009**: System MUST implement health check endpoints for monitoring
- **FR-010**: System MUST support session management to maintain conversational context
- **FR-011**: System MUST filter content by course modules (ROS2, Gazebo+Unity, Isaac, VLA) when requested
- **FR-012**: System MUST handle concurrent user requests efficiently
- **FR-013**: System MUST validate input parameters and return appropriate error messages
- **FR-014**: System MUST log interactions for debugging and analytics purposes
- **FR-015**: System MUST load configuration from environment variables securely

*Example of marking unclear requirements:*

- **FR-016**: System MUST handle user authentication using standard token-based methods
- **FR-017**: System MUST retain chat sessions for 30 days for continuity
- **FR-018**: System MUST rate-limit requests to prevent abuse (100 requests per minute per user)

### Key Entities *(include if feature involves data)*

- **Course Content Chunk**: Represents a segment of course material with associated metadata including document ID, path, title, module, headings, chunk index, and text hash
- **Chat Session**: Represents a conversation between a user and the chatbot, containing the conversation history and user identification
- **Content Representation**: Represents the processed form of content chunks for semantic similarity search
- **Citation Reference**: Contains source information (document path, heading, chunk ID) for answer attribution

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Students can ask questions about course content and receive relevant answers with source citations within 5 seconds
- **SC-002**: The system successfully processes 95% of questions with appropriate responses based on course material
- **SC-003**: Content ingestion processes all 4 course modules (ROS2, Gazebo+Unity, Isaac, VLA) with proper metadata tagging
- **SC-004**: The selected text mode correctly restricts answers to only the provided text snippet without incorporating external knowledge 98% of the time
- **SC-005**: The system handles at least 50 concurrent users without significant performance degradation
- **SC-006**: Students report 80% satisfaction with answer relevance and accuracy in post-interaction surveys
- **SC-007**: Content ingestion completes within 10 minutes for typical course updates
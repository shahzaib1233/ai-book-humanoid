# Research: RAG Chatbot Backend

## Decision: Chunking approach
**Rationale**: Heading-aware chunking (Option B) was chosen over fixed-size chunking (Option A) because it preserves the semantic context and hierarchical structure of the textbook content, which is crucial for accurate citations and reducing hallucination in responses. This approach maintains chapter and section boundaries that are meaningful to students studying Physical AI & Humanoid Robotics.

**Alternatives considered**:
- Fixed-size chunking: simpler to implement but would break up logical content sections
- Sentence-based chunking: would preserve some context but not the full hierarchical structure

## Decision: Generation Provider
**Rationale**: Pluggable generator interface (Option B) was chosen over single-provider approach (Option A) to provide flexibility for future enhancements and to align with the academic requirement for reproducibility. This allows the system to work with different LLM providers (Cohere, OpenAI, local models) while maintaining consistent interfaces.

**Alternatives considered**:
- Cohere-only: simpler but less flexible for future requirements
- OpenAI-only: would tie the system to a specific provider

## Decision: Citation format
**Rationale**: Structured citations object (Option B) was chosen over inline markdown footnotes (Option A) to provide more detailed citation information that can be properly processed and displayed by the frontend UI. This aligns with academic standards requiring proper APA-style citations.

**Alternatives considered**:
- Inline markdown: simpler but less structured for frontend processing
- Raw text citations: less flexible for different display formats

## Decision: Selected text enforcement
**Rationale**: Hard constraint approach (Option B) was chosen over prompt-only constraint (Option A) to ensure strict adherence to the requirement that selected-text mode answers only from the provided text snippet. This provides a reliable guarantee that the system won't incorporate external knowledge when it shouldn't.

**Alternatives considered**:
- Prompt-only constraint: simpler but risk of LLM ignoring the constraint
- Soft constraint with warnings: less reliable enforcement

## Technical Research Findings

### Qdrant Vector Database
- Supports semantic search with filtering capabilities
- Can store metadata alongside vector embeddings
- Offers cloud-hosted solution for easy deployment
- Python SDK available for integration

### Cohere Embeddings
- High-quality embeddings suitable for academic content
- Good performance for technical/educational material
- Rate limits and costs appropriate for educational use
- Python SDK available with good documentation

### FastAPI Framework
- Modern Python web framework with built-in OpenAPI documentation
- Asynchronous support for handling concurrent requests
- Pydantic integration for request/response validation
- Excellent performance characteristics for API endpoints

### Content Parsing
- Markdown files from Docusaurus can be parsed using Python libraries like `markdown` or `mistune`
- YAML frontmatter can be extracted using `pyyaml`
- Heading hierarchy can be preserved during chunking process
- Text extraction while maintaining document structure is feasible

### Security Considerations
- API keys must be loaded from environment variables only
- Rate limiting should be implemented to prevent abuse
- Input validation required for all user-provided content
- CORS configuration needed for frontend integration

## Architecture Validation

### Ingestion Pipeline
- Document scanning and parsing is technically feasible
- Chunking with heading preservation is achievable
- Embedding generation and storage in Qdrant is supported
- Metadata storage in Postgres follows best practices

### Query Pipeline
- Question embedding and semantic search is technically sound
- Context building from retrieved chunks is achievable
- Grounded response generation with citations is possible
- Selected-text mode constraint can be reliably enforced

### Frontend Integration
- REST API design supports Docusaurus frontend integration
- CORS configuration will allow cross-origin requests
- Response format supports citation display requirements
# Data Model: RAG Chatbot Backend

## Entity: Course Content Chunk

**Description**: Represents a segment of course material with associated metadata for retrieval and citation purposes.

**Fields**:
- `chunk_id`: UUID (Primary Key) - Unique identifier for the chunk
- `doc_id`: String - Document identifier from source content
- `doc_path`: String - File path of the source document
- `title`: String - Title of the source document
- `module`: String - Course module identifier (ROS2, Gazebo+Unity, Isaac, VLA)
- `headings`: JSON - Hierarchy of headings that contain this chunk
- `chunk_index`: Integer - Sequential index of chunk within document
- `text_content`: Text - The actual text content of the chunk
- `text_hash`: String - Hash of the text content for change detection
- `qdrant_point_id`: UUID - Reference to the corresponding vector in Qdrant
- `created_at`: DateTime - Timestamp of chunk creation
- `updated_at`: DateTime - Timestamp of last update

**Validation Rules**:
- `doc_path` must be a valid path reference
- `text_content` must not exceed 1000 tokens (approx. 750 words)
- `module` must be one of the defined course modules
- `text_hash` must be unique per `doc_path` and `chunk_index`

## Entity: Chat Session

**Description**: Represents a conversation between a user and the chatbot, containing the conversation history and user identification.

**Fields**:
- `session_id`: UUID (Primary Key) - Unique identifier for the session
- `user_id`: String (Optional) - Identifier for authenticated user
- `created_at`: DateTime - Timestamp of session creation
- `updated_at`: DateTime - Timestamp of last activity
- `expires_at`: DateTime - Expiration timestamp (30 days from last activity)
- `conversation_history`: JSON - Array of conversation turns

**Validation Rules**:
- `session_id` must be unique
- `expires_at` must be 30 days after `created_at`
- `conversation_history` must not exceed 100 turns

## Entity: Embedding Vector Reference

**Description**: Links content chunks to their vector representations in Qdrant for semantic search.

**Fields**:
- `vector_ref_id`: UUID (Primary Key) - Unique identifier for the reference
- `chunk_id`: UUID (Foreign Key) - Reference to the content chunk
- `qdrant_collection`: String - Name of the Qdrant collection
- `qdrant_point_id`: UUID - ID of the point in Qdrant
- `embedding_dimension`: Integer - Dimension of the embedding vector
- `created_at`: DateTime - Timestamp of vector creation

**Validation Rules**:
- `qdrant_point_id` must be unique within the collection
- `chunk_id` must reference an existing content chunk
- `embedding_dimension` must match the configured vector dimension

## Entity: Citation Reference

**Description**: Contains source information for answer attribution to maintain academic integrity.

**Fields**:
- `citation_id`: UUID (Primary Key) - Unique identifier for the citation
- `answer_id`: UUID - Reference to the generated answer
- `chunk_id`: UUID (Foreign Key) - Reference to the source chunk
- `doc_path`: String - Path to the source document
- `heading_path`: String - Full heading hierarchy to the content
- `chunk_index`: Integer - Position of the chunk in the document
- `confidence_score`: Float - Confidence in the citation relevance (0.0-1.0)
- `created_at`: DateTime - Timestamp of citation creation

**Validation Rules**:
- `confidence_score` must be between 0.0 and 1.0
- `chunk_id` must reference an existing content chunk
- `heading_path` must not be empty

## Entity: Ingestion Log

**Description**: Tracks content ingestion operations for monitoring and debugging purposes.

**Fields**:
- `log_id`: UUID (Primary Key) - Unique identifier for the log entry
- `operation_type`: String - Type of operation (ingest, update, delete)
- `doc_path`: String - Path of the document being processed
- `status`: String - Status of the operation (success, failed, partial)
- `error_message`: Text (Optional) - Error details if operation failed
- `processed_chunks`: Integer - Number of chunks processed
- `start_time`: DateTime - When the operation started
- `end_time`: DateTime - When the operation completed
- `created_at`: DateTime - Timestamp of log entry creation

**Validation Rules**:
- `operation_type` must be one of: 'ingest', 'update', 'delete'
- `status` must be one of: 'success', 'failed', 'partial'
- `end_time` must be after `start_time` if operation completed

## Relationships

### Content Chunk → Citation Reference
- One-to-Many: Each content chunk can be referenced by multiple citations
- Foreign Key: `chunk_id` in Citation Reference references `chunk_id` in Content Chunk

### Chat Session → Citation Reference
- One-to-Many: Each chat session can generate multiple citations
- Implicit: Citations are associated with answers within the session's conversation history

### Content Chunk → Embedding Vector Reference
- One-to-One: Each content chunk has one corresponding vector reference
- Foreign Key: `chunk_id` in Embedding Vector Reference references `chunk_id` in Content Chunk

### Ingestion Log → Content Chunk
- One-to-Many: Each ingestion operation can create multiple content chunks
- Relationship: Chunks created during an ingestion operation are associated with the log entry via `doc_path`

## State Transitions

### Ingestion Log States
- `pending` → `processing` → `success`/`failed`
- Status changes based on the outcome of the ingestion operation

### Chat Session States
- `active` → `inactive` → `expired`
- Sessions become inactive after 30 minutes of no activity
- Sessions become expired after 30 days from last activity
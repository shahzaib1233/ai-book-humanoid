# RAG Chatbot Backend

This is the backend service for the Retrieval-Augmented Generation (RAG) chatbot for the Physical AI & Humanoid Robotics textbook. The system provides two modes of interaction:

1. **Normal Q&A**: Semantic search across course content to answer questions
2. **Selected Text Q&A**: Answers based only on user-highlighted text

## Features

- **Question Answering**: Ask questions about the textbook content with proper citations
- **Selected Text Mode**: Ask questions about specific text selections without using global corpus
- **Content Ingestion**: Parse and index Docusaurus markdown files for retrieval
- **Citation Tracking**: All answers include proper academic citations
- **Session Management**: Maintain conversation history across requests
- **Rate Limiting**: Prevent abuse with configurable rate limits

## Architecture

- **Framework**: FastAPI for high-performance API development
- **Embeddings**: Cohere for generating text embeddings
- **Vector Database**: Qdrant for semantic search
- **Metadata Storage**: Neon Serverless Postgres for document metadata
- **Language**: Python 3.11

## API Endpoints

### Chat Endpoints

- `POST /api/chat/ask` - Ask a question about course content
- `POST /api/chat/ask_selected` - Ask a question about selected text only

### Ingestion Endpoints

- `POST /api/ingest/run` - Trigger content ingestion process
- `GET /api/health` - Health check endpoint

### Example Request

```bash
# Normal Q&A
curl -X POST http://localhost:8000/api/chat/ask \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What is ROS2?",
    "top_k": 3,
    "filters": {
      "module": "ROS2"
    }
  }'

# Selected Text Q&A
curl -X POST http://localhost:8000/api/chat/ask_selected \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Explain this concept?",
    "selected_text": "The Robot Operating System (ROS2) is a flexible framework...",
    "page_url": "https://example.com/docs/ros2/introduction",
    "page_title": "ROS2 Introduction"
  }'

# Content Ingestion
curl -X POST http://localhost:8000/api/ingest/run \
  -H "Content-Type: application/json" \
  -d '{
    "source_path": "docs/",
    "force_reprocess": false
  }'
```

## Environment Variables

Create a `.env` file with the following variables:

```env
COHERE_API_KEY=your_cohere_api_key_here
QDRANT_URL=your_qdrant_cluster_url_here
QDRANT_API_KEY=your_qdrant_api_key_here
NEON_DATABASE_URL=your_neon_database_connection_string_here
SECRET_KEY=your_secret_key_for_authentication_here
DEBUG=false
LOG_LEVEL=info
MAX_CONTENT_LENGTH=10000
DEFAULT_TOP_K=5
SESSION_EXPIRY_DAYS=30
```

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment variables (copy `.env.example` to `.env` and fill in values)

3. Start the server:
   ```bash
   uvicorn app.main:app --reload
   ```

## Content Ingestion

Before the chatbot can answer questions about your textbook, you need to ingest the content:

### Method 1: Using the ingestion script (Recommended)
```bash
python run_ingestion.py
```

### Method 2: Using the API endpoint
```bash
curl -X POST http://localhost:8000/api/ingest/run \
  -H "Content-Type: application/json" \
  -d '{
    "source_path": "docs/",
    "force_reprocess": true
  }'
```

### Verify ingestion
To check if your content has been properly ingested:
```bash
python check_ingestion.py
```

## Testing

Run the test suite:

```bash
# Run all tests
pytest

# Run specific test types
pytest tests/unit/
pytest tests/integration/
pytest tests/contract/
```

## Development

The project follows a modular architecture:

- `app/api/` - API route definitions
- `app/services/` - Business logic implementations
- `app/db/` - Database models and connections
- `app/ingest/` - Content ingestion pipeline
- `app/schemas/` - Pydantic request/response models
- `app/utils/` - Utility functions
- `app/middleware/` - Request processing middleware

## Deployment

The backend can be deployed using standard Python web server deployment methods. Make sure to configure the environment variables appropriately for your deployment environment.
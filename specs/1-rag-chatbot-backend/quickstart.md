# Quickstart: RAG Chatbot Backend

## Prerequisites

- Python 3.11+
- pip package manager
- Access to Cohere API (for embeddings and generation)
- Qdrant Cloud account (or local Qdrant instance)
- Neon Serverless Postgres account

## Setup

### 1. Clone and Navigate to Backend Directory

```bash
cd backend
```

### 2. Create Virtual Environment and Install Dependencies

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Copy the example environment file and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env` with your specific values:

```env
COHERE_API_KEY=your_cohere_api_key
QDRANT_URL=your_qdrant_cluster_url
QDRANT_API_KEY=your_qdrant_api_key
NEON_DATABASE_URL=your_neon_database_connection_string
SECRET_KEY=your_secret_key_for_authentication
```

### 4. Initialize Database Tables

Run the database initialization script to create required tables:

```bash
python -m app.db.init
```

### 5. Start the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Chat Endpoints

**Normal Q&A**:
```
POST /api/chat/ask
Content-Type: application/json

{
  "question": "What is ROS2?",
  "user_id": "optional-user-id",
  "session_id": "optional-session-id",
  "top_k": 5,
  "filters": {
    "module": "ROS2"
  }
}
```

**Selected Text Q&A**:
```
POST /api/chat/ask_selected
Content-Type: application/json

{
  "question": "Explain this concept?",
  "selected_text": "The Robot Operating System (ROS2) is a flexible framework...",
  "page_url": "optional-page-url",
  "page_title": "optional-page-title"
}
```

### Ingestion Endpoint

**Trigger Content Ingestion**:
```
POST /api/ingest/run
Content-Type: application/json

{
  "source_path": "docs/",
  "force_reprocess": false
}
```

### Health Check

**Check Backend Health**:
```
GET /api/health
```

## Basic Usage

### 1. Ingest Course Content

Before using the chat functionality, you need to ingest the course content:

```bash
curl -X POST http://localhost:8000/api/ingest/run \
  -H "Content-Type: application/json" \
  -d '{"source_path": "docs/"}'
```

### 2. Ask Questions

Once content is ingested, you can ask questions:

```bash
curl -X POST http://localhost:8000/api/chat/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What are the key features of ROS2?", "top_k": 3}'
```

### 3. Ask About Selected Text

To use the selected text functionality:

```bash
curl -X POST http://localhost:8000/api/chat/ask_selected \
  -H "Content-Type: application/json" \
  -d '{"question": "What does this mean?", "selected_text": "ROS2 provides improved security..."}'
```

## Testing

Run the test suite to verify functionality:

```bash
pytest tests/
```

For unit tests only:
```bash
pytest tests/unit/
```

For integration tests only:
```bash
pytest tests/integration/
```

## Docker Setup (Alternative)

If you prefer using Docker:

```bash
docker-compose up --build
```

This will start the application with all dependencies configured.
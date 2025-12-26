# Complete Setup: RAG Chatbot with Textbook Content in Qdrant

This guide will help you set up the complete RAG Chatbot system and populate Qdrant with your textbook content.

## Prerequisites

Before running the setup, you need:

1. **API Keys and URLs**:
   - Cohere API Key (for embeddings and generation)
   - Qdrant URL (for vector storage)
   - Neon Database URL (for metadata storage)

2. **Your Textbook Content**:
   - Located in the `docs/` directory (I can see you have modules 1-4)

## Step 1: Configure Environment Variables

Create a `.env` file in the `backend/` directory with your credentials:

```bash
cd backend
```

Create `.env` file:
```env
COHERE_API_KEY=your_cohere_api_key_here
QDRANT_URL=your_qdrant_cluster_url_here
QDRANT_API_KEY=your_qdrant_api_key_here  # if required
NEON_DATABASE_URL=your_neon_database_connection_string_here
SECRET_KEY=your_secret_key_for_authentication_here

# Optional settings
DEBUG=false
LOG_LEVEL=info
MAX_CONTENT_LENGTH=10000
DEFAULT_TOP_K=5
SESSION_EXPIRY_DAYS=30
```

## Step 2: Run the Complete Setup

### On Windows:
```bash
setup_qdrant.bat
```

### On Linux/Mac:
```bash
chmod +x setup_qdrant.sh
./setup_qdrant.sh
```

### Or run manually:
```bash
cd backend
pip install -r requirements.txt
python setup_and_ingest.py
```

## What the Setup Does

1. **Validates your environment** - checks all required API keys are set
2. **Initializes database tables** - creates PostgreSQL tables for metadata
3. **Connects to Qdrant** - establishes connection to your vector database
4. **Ingests textbook content** - processes all markdown files in `docs/`
5. **Creates embeddings** - generates vector representations of your content
6. **Populates Qdrant** - stores vectors for semantic search
7. **Verifies completion** - confirms content is in Qdrant

## Expected Output

When successful, you should see output like:
```
✅ Collection 'course_content_embeddings' exists
📊 Points count: 150
🔗 Indexed vectors: 150
🎉 Qdrant collection is populated with your textbook content!
✨ Your chatbot can now answer questions using semantic search
```

## Troubleshooting

### Common Issues:

1. **Missing API Keys**: Make sure all required environment variables are set
2. **Connection Issues**: Verify your Qdrant and database URLs are correct
3. **Rate Limits**: If you have many documents, the process might take time

### Verification Commands:

After setup, you can verify the process worked:

**Check Qdrant status:**
```bash
python check_ingestion.py
```

**Test the backend API:**
```bash
curl http://localhost:8000/api/health
```

**Check if collection exists in Qdrant:**
If you have Qdrant dashboard access, look for a collection named `course_content_embeddings`

## Next Steps

Once the setup is complete:

1. **Start the backend server:**
```bash
cd backend
uvicorn app.main:app --reload
```

2. **Start the frontend:**
```bash
npm start
```

3. **Use the chatbot** - the floating chat icon on any page will now have access to your textbook content!

## Architecture

The system creates:
- **Qdrant Collection**: `course_content_embeddings` with vectorized textbook content
- **PostgreSQL Tables**: Metadata about content chunks for citations
- **Frontend Integration**: Floating chat widget on all textbook pages
- **API Endpoints**: `/api/chat/ask` and `/api/chat/ask_selected` for both chat modes

Your textbook content is now fully integrated into the RAG system and ready for students to ask questions about!
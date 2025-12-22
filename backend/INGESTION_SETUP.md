# Content Ingestion Setup

This document explains how to populate your Qdrant vector database with your textbook content.

## Prerequisites

Before running the ingestion process, ensure:

1. **Backend is configured** with proper API keys in `.env`:
   - `COHERE_API_KEY` - for text embeddings
   - `QDRANT_URL` - for vector storage
   - `NEON_DATABASE_URL` - for metadata storage

2. **Textbook content exists** in the `docs/` directory in your project root

3. **Backend server is running** (optional, for API-based ingestion)

## Running Content Ingestion

### Method 1: Using the Ingestion Script (Recommended)

Run the ingestion directly using the Python script:

```bash
cd backend
python run_ingestion.py
```

This will:
- Parse all markdown files in the `docs/` directory
- Chunk the content preserving headings
- Generate embeddings using Cohere
- Store vectors in Qdrant
- Store metadata in PostgreSQL

### Method 2: Using the API Endpoint

If your backend is running, you can trigger ingestion via the API:

```bash
curl -X POST http://localhost:8000/api/ingest/run \
  -H "Content-Type: application/json" \
  -d '{
    "source_path": "docs/",
    "force_reprocess": true
  }'
```

## Verification

After running the ingestion:

1. **Check the console output** for success messages
2. **Verify in Qdrant dashboard** that collections have been created
3. **Test the chat functionality** to ensure content is accessible

## Troubleshooting

### Common Issues:

1. **Missing API Keys**: Ensure all required environment variables are set
2. **Path Issues**: Verify the docs directory exists and contains markdown files
3. **Connection Issues**: Check that Qdrant and PostgreSQL are accessible
4. **Rate Limits**: If you have many documents, consider processing in batches

### Verifying Qdrant Collection:

If you have access to the Qdrant dashboard or API, you should see a collection named `course_content_embeddings` with your textbook content.

## Content Structure

The ingestion process will:
- Preserve document hierarchy (headings, sections)
- Create semantic chunks of appropriate size
- Maintain metadata (file path, headings, module, etc.)
- Generate embeddings for semantic search

Your textbook content will be available for both:
- General Q&A: Questions about any topic in the book
- Selected text Q&A: Questions about highlighted content only
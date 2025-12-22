#!/usr/bin/env python3
"""
Complete setup and ingestion script for the RAG Chatbot.
This will configure the database, connect to Qdrant, and ingest all textbook content.
"""

import os
import sys
import time
from dotenv import load_dotenv

# Fix Windows Unicode console issues
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

# Load environment variables
load_dotenv()

# Add the app directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.'))

def check_environment():
    """Check if all required environment variables are set."""
    print("Checking environment variables...")

    required_vars = [
        'COHERE_API_KEY',
        'QDRANT_URL',
        'NEON_DATABASE_URL'
    ]

    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)

    if missing_vars:
        print(f"[ERROR] Missing required environment variables: {', '.join(missing_vars)}")
        print("\nPlease set these variables in your .env file:")
        print("Create a .env file in the backend directory with:")
        print("COHERE_API_KEY=your_cohere_api_key")
        print("QDRANT_URL=your_qdrant_url")
        print("QDRANT_API_KEY=your_qdrant_api_key (if required)")
        print("NEON_DATABASE_URL=your_neon_database_url")
        print("SECRET_KEY=your_secret_key")
        return False

    print("[SUCCESS] All required environment variables are set")
    return True

def initialize_database():
    """Initialize database tables."""
    print("\nInitializing database tables...")

    try:
        from app.db.connection import init_db
        init_db()
        print("[SUCCESS] Database tables initialized successfully")
        return True
    except Exception as e:
        print(f"[ERROR] Error initializing database: {e}")
        return False

def check_docs_directory():
    """Check if the docs directory exists and has content."""
    print("\nChecking docs directory...")

    docs_path = os.path.join(os.path.dirname(__file__), '..', 'docs')

    if not os.path.exists(docs_path):
        print(f"[ERROR] Docs directory does not exist: {docs_path}")
        return False

    # Count markdown files
    import glob
    markdown_files = glob.glob(os.path.join(docs_path, "**/*.md"), recursive=True)

    if not markdown_files:
        print(f"[ERROR] No markdown files found in {docs_path}")
        return False

    print(f"[SUCCESS] Found {len(markdown_files)} markdown files in docs directory")

    # Show some example files
    print("Sample files to be ingested:")
    for file in markdown_files[:5]:  # Show first 5 files
        rel_path = os.path.relpath(file, os.path.join(os.path.dirname(__file__), '..'))
        print(f"  - {rel_path}")

    if len(markdown_files) > 5:
        print(f"  ... and {len(markdown_files) - 5} more files")

    return True

def run_ingestion():
    """Run the content ingestion process."""
    print("\nStarting content ingestion...")

    try:
        from app.ingest.ingest_docs import IngestionService
        from app.db.connection import get_db

        # Initialize the ingestion service
        ingestion_service = IngestionService()
        print("[SUCCESS] Ingestion service initialized successfully")

        # Get database session (get_db() returns a session directly)
        db = get_db()
        print("[SUCCESS] Database connection established")

        # Define the source path
        source_path = os.path.join(os.path.dirname(__file__), '..', 'docs')
        print(f"[INFO] Ingesting from: {source_path}")

        # Run the ingestion
        result = ingestion_service.ingest_documents(
            source_path=source_path,
            force_reprocess=True,  # Force reprocessing to ensure fresh data
            db=db
        )

        print(f"[SUCCESS] Ingestion completed successfully!")
        print(f"[INFO] Processed {result['processed_count']} documents")
        if result['error_count'] > 0:
            print(f"[WARNING] Encountered {result['error_count']} errors")

        print(f"[INFO] Message: {result['message']}")

        db.close()
        return True

    except Exception as e:
        print(f"[ERROR] Error during ingestion: {e}")
        import traceback
        traceback.print_exc()
        return False

def verify_qdrant():
    """Verify that content was added to Qdrant."""
    print("\nVerifying Qdrant collection...")

    try:
        from app.db.qdrant_client import QdrantService

        qdrant_service = QdrantService()
        collection_name = "course_content_embeddings"

        # Try to get collection info
        collection_info = qdrant_service.client.get_collection(collection_name)

        print(f"[SUCCESS] Collection '{collection_name}' exists")
        print(f"[INFO] Points count: {collection_info.points_count}")
        print(f"[INFO] Indexed vectors: {collection_info.indexed_vectors_count}")

        if collection_info.points_count > 0:
            print("[SUCCESS] Qdrant collection is populated with your textbook content!")
            print("[INFO] Your chatbot can now answer questions using semantic search")
            return True
        else:
            print("[WARNING] Collection exists but is empty")
            return False

    except Exception as e:
        print(f"[ERROR] Error verifying Qdrant: {e}")
        return False

def main():
    print("RAG Chatbot Setup and Ingestion Process")
    print("=" * 50)

    # Step 1: Check environment
    if not check_environment():
        return False

    # Step 2: Initialize database
    if not initialize_database():
        return False

    # Step 3: Check docs directory
    if not check_docs_directory():
        return False

    # Step 4: Run ingestion
    if not run_ingestion():
        return False

    # Step 5: Verify Qdrant
    time.sleep(2)  # Brief pause to ensure data is written
    if not verify_qdrant():
        return False

    print("\n" + "=" * 50)
    print("[SUCCESS] Your textbook content is now in Qdrant!")
    print("[INFO] The chatbot can answer questions about your textbook")
    print("[INFO] Frontend integration is ready to use the content")
    print("=" * 50)

    return True

if __name__ == "__main__":
    success = main()
    if not success:
        print("\n[ERROR] Setup failed. Please check the error messages above.")
        sys.exit(1)
    else:
        print("\n[SUCCESS] Setup completed successfully!")
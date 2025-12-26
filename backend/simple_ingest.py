#!/usr/bin/env python3
"""
Simple ingestion script that ensures database is initialized before ingestion.
"""

import os
import sys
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

def main():
    print("Simple Ingestion Process")
    print("=" * 30)

    # Check environment variables
    required_vars = ['COHERE_API_KEY', 'QDRANT_URL', 'NEON_DATABASE_URL']
    missing_vars = [var for var in required_vars if not os.getenv(var)]

    if missing_vars:
        print(f"[ERROR] Missing required environment variables: {', '.join(missing_vars)}")
        return False

    print("[SUCCESS] All required environment variables are set")

    # Initialize database tables first
    print("\n[INFO] Initializing database tables...")
    try:
        from app.db.connection import init_db
        init_db()
        print("[SUCCESS] Database tables initialized")
    except Exception as e:
        print(f"[ERROR] Failed to initialize database: {e}")
        return False

    # Verify docs directory exists
    docs_path = os.path.join(os.path.dirname(__file__), '..', 'docs')
    if not os.path.exists(docs_path):
        print(f"[ERROR] Docs directory does not exist: {docs_path}")
        return False

    # Count markdown files
    import glob
    markdown_files = glob.glob(os.path.join(docs_path, "**/*.md"), recursive=True)
    print(f"[INFO] Found {len(markdown_files)} markdown files to process")

    # Initialize the ingestion service (this will also call init_db() again, which is safe)
    print("\n[INFO] Initializing ingestion service...")
    try:
        from app.ingest.ingest_docs import IngestionService
        from app.db.connection import get_db

        ingestion_service = IngestionService()
        print("[SUCCESS] Ingestion service initialized")

        # Get database session
        db = get_db()
        print("[SUCCESS] Database session established")

        # Run ingestion
        print(f"[INFO] Starting ingestion from: {docs_path}")

        result = ingestion_service.ingest_documents(
            source_path=docs_path,
            force_reprocess=True,
            db=db
        )

        print(f"[SUCCESS] Ingestion completed!")
        print(f"[INFO] Processed {result['processed_count']} documents")
        if result['error_count'] > 0:
            print(f"[WARNING] Encountered {result['error_count']} errors")
        print(f"[INFO] Message: {result['message']}")

        db.close()
        return True

    except Exception as e:
        print(f"[ERROR] Ingestion failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    if success:
        print("\n[SUCCESS] Ingestion process completed successfully!")
    else:
        print("\n[ERROR] Ingestion process failed!")
        sys.exit(1)
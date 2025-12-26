#!/usr/bin/env python3
"""
Initialize the database tables first, then run ingestion.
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
    print("Database Initialization and Ingestion Process")
    print("=" * 50)

    # Check environment variables
    required_vars = ['COHERE_API_KEY', 'QDRANT_URL', 'NEON_DATABASE_URL']
    missing_vars = [var for var in required_vars if not os.getenv(var)]

    if missing_vars:
        print(f"[ERROR] Missing required environment variables: {', '.join(missing_vars)}")
        return False

    print("[SUCCESS] All required environment variables are set")

    # Initialize database tables
    print("\n[INFO] Initializing database tables...")
    try:
        from app.db.connection import init_db

        # This will create all tables if they don't exist
        init_db()
        print("[SUCCESS] Database tables initialized successfully")

        # Verify tables were created by trying to connect and list them
        from app.db.connection import engine
        from sqlalchemy import inspect

        inspector = inspect(engine)
        tables = inspector.get_table_names()
        print(f"[INFO] Available tables: {tables}")

        # Check if our expected tables exist
        expected_tables = {'course_content_chunks', 'chat_sessions', 'ingestion_logs'}
        existing_tables = set(tables)
        missing_tables = expected_tables - existing_tables

        if missing_tables:
            print(f"[ERROR] Missing expected tables: {missing_tables}")
            return False
        else:
            print(f"[SUCCESS] All expected tables exist: {expected_tables}")

    except Exception as e:
        print(f"[ERROR] Failed to initialize database: {e}")
        import traceback
        traceback.print_exc()
        return False

    # Now run the ingestion
    print("\n[INFO] Starting content ingestion...")

    try:
        from app.ingest.ingest_docs import IngestionService
        from app.db.connection import get_db

        # Initialize the ingestion service
        ingestion_service = IngestionService()
        print("[SUCCESS] Ingestion service initialized")

        # Get database session
        db = get_db()
        print("[SUCCESS] Database session established")

        # Define source path
        docs_path = os.path.join(os.path.dirname(__file__), '..', 'docs')
        print(f"[INFO] Ingesting from: {docs_path}")

        # Run ingestion
        result = ingestion_service.ingest_documents(
            source_path=docs_path,
            force_reprocess=True,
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
        print(f"[ERROR] Ingestion failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    if success:
        print("\n[SUCCESS] Database initialization and ingestion completed successfully!")
    else:
        print("\n[ERROR] Process failed!")
        sys.exit(1)
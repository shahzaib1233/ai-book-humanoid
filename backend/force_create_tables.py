#!/usr/bin/env python3
"""
Force create database tables and then run ingestion.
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
    print("Force Creating Database Tables and Running Ingestion")
    print("=" * 60)

    # Check environment variables
    required_vars = ['COHERE_API_KEY', 'QDRANT_URL', 'NEON_DATABASE_URL']
    missing_vars = [var for var in required_vars if not os.getenv(var)]

    if missing_vars:
        print(f"[ERROR] Missing required environment variables: {', '.join(missing_vars)}")
        return False

    print("[SUCCESS] All required environment variables are set")

    try:
        # Import and create tables directly
        print("\n[INFO] Creating database tables directly...")
        from app.db.connection import engine
        from app.db.models import Base

        print("[INFO] Creating all tables...")
        Base.metadata.create_all(engine)
        print("[SUCCESS] All database tables created successfully")

        # Verify tables were created
        from sqlalchemy import inspect
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        print(f"[INFO] Available tables: {tables}")

        expected_tables = {'course_content_chunks', 'chat_sessions', 'ingestion_logs'}
        existing_tables = set(tables)
        missing_tables = expected_tables - existing_tables

        if missing_tables:
            print(f"[ERROR] Missing expected tables: {missing_tables}")
            return False
        else:
            print(f"[SUCCESS] All expected tables exist: {expected_tables}")

        # Now run the ingestion
        print("\n[INFO] Starting content ingestion...")

        # Verify docs directory exists
        docs_path = os.path.join(os.path.dirname(__file__), '..', 'docs')
        if not os.path.exists(docs_path):
            print(f"[ERROR] Docs directory does not exist: {docs_path}")
            return False

        # Count markdown files
        import glob
        markdown_files = glob.glob(os.path.join(docs_path, "**/*.md"), recursive=True)
        print(f"[INFO] Found {len(markdown_files)} markdown files to process")

        # Initialize the ingestion service
        print("\n[INFO] Initializing ingestion service...")
        from app.ingest.ingest_docs import IngestionService
        from app.db.connection import get_db

        ingestion_service = IngestionService()
        print("[SUCCESS] Ingestion service initialized")

        # Get database session
        db = get_db()
        print("[SUCCESS] Database session established")

        # Run ingestion
        print(f"\n[INFO] Starting ingestion from: {docs_path}")

        result = ingestion_service.ingest_documents(
            source_path=docs_path,
            force_reprocess=True,
            db=db
        )

        print(f"\n[SUCCESS] Ingestion completed!")
        print(f"[INFO] Processed {result['processed_count']} documents")
        if result['error_count'] > 0:
            print(f"[WARNING] Encountered {result['error_count']} errors")
        print(f"[INFO] Message: {result['message']}")

        db.close()

        # Verify content in Qdrant
        print("\n[INFO] Verifying content in Qdrant...")
        from app.db.qdrant_client import QdrantService

        qdrant_service = QdrantService()
        collection_name = "course_content_embeddings"

        try:
            collection_info = qdrant_service.client.get_collection(collection_name)
            print(f"[SUCCESS] Collection '{collection_name}' has {collection_info.points_count} content chunks")

            if collection_info.points_count > 0:
                print(f"[SUCCESS] Your textbook content is now in Qdrant!")

                # Get sample points to verify content
                sample_points = qdrant_service.client.scroll(
                    collection_name=collection_name,
                    limit=2,
                )

                points, _ = sample_points

                if points:
                    print(f"[INFO] Sample content verified in Qdrant:")
                    for i, point in enumerate(points, 1):
                        payload = point.payload
                        doc_path = payload.get('doc_path', 'Unknown')
                        print(f"  {i}. Document: {os.path.basename(doc_path)}")

                        content_preview = payload.get('text_content', '')[:80] + "..." if len(payload.get('text_content', '')) > 80 else payload.get('text_content', '')
                        print(f"     Preview: {content_preview}")

                print(f"\n[SUCCESS] Ready for chatbot! The system can now answer questions about your textbook.")
                return True
            else:
                print("[WARNING] Collection exists but is empty")
                return True

        except Exception as verify_e:
            print(f"[ERROR] Could not verify Qdrant collection: {verify_e}")
            return False

    except Exception as e:
        print(f"[ERROR] Operation failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    if success:
        print("\n[SUCCESS] Database tables created and content ingestion completed successfully!")
    else:
        print("\n[ERROR] Process failed!")
        sys.exit(1)
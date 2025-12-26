#!/usr/bin/env python3
"""
Direct ingestion script to populate Qdrant with textbook content.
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
    print("Direct Content Ingestion to Qdrant")
    print("=" * 40)

    # Check environment variables
    required_vars = ['COHERE_API_KEY', 'QDRANT_URL', 'NEON_DATABASE_URL']
    missing_vars = [var for var in required_vars if not os.getenv(var)]

    if missing_vars:
        print(f"[ERROR] Missing required environment variables: {', '.join(missing_vars)}")
        return False

    print("[SUCCESS] All required environment variables are set")

    # Verify docs directory exists
    docs_path = os.path.join(os.path.dirname(__file__), '..', 'docs')
    if not os.path.exists(docs_path):
        print(f"[ERROR] Docs directory does not exist: {docs_path}")
        return False

    # Count markdown files
    import glob
    markdown_files = glob.glob(os.path.join(docs_path, "**/*.md"), recursive=True)
    print(f"[INFO] Found {len(markdown_files)} markdown files to process")

    if len(markdown_files) == 0:
        print("[ERROR] No markdown files found in docs directory")
        return False

    print("[INFO] Sample files to be ingested:")
    for file in markdown_files[:3]:  # Show first 3 files
        rel_path = os.path.relpath(file, os.path.join(os.path.dirname(__file__), '..'))
        print(f"  - {rel_path}")

    if len(markdown_files) > 3:
        print(f"  ... and {len(markdown_files) - 3} more files")

    try:
        # Initialize database tables first
        print("\n[INFO] Initializing database tables...")
        from app.db.connection import init_db
        init_db()
        print("[SUCCESS] Database tables initialized")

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
        print("[INFO] This may take a few minutes depending on content size...")

        result = ingestion_service.ingest_documents(
            source_path=docs_path,
            force_reprocess=True,  # Force reprocessing to ensure all content is ingested
            db=db
        )

        print(f"\n[SUCCESS] ✅ Ingestion completed successfully!")
        print(f"[INFO] Processed {result['processed_count']} documents")
        if result['error_count'] > 0:
            print(f"[WARNING] Encountered {result['error_count']} errors during processing")
        print(f"[INFO] Message: {result['message']}")

        db.close()

        # Now verify the content is in Qdrant
        print("\n[INFO] Verifying content in Qdrant...")
        from app.db.qdrant_client import QdrantService

        qdrant_service = QdrantService()
        collection_name = "course_content_embeddings"

        try:
            collection_info = qdrant_service.client.get_collection(collection_name)
            print(f"[SUCCESS] Collection '{collection_name}' has {collection_info.points_count} content chunks")

            if collection_info.points_count > 0:
                print(f"[SUCCESS] 🎉 Your textbook content is now in Qdrant!")

                # Try to get a sample of the ingested content
                try:
                    sample_points = qdrant_service.client.scroll(
                        collection_name=collection_name,
                        limit=2,
                    )

                    points, _ = sample_points  # scroll returns (points, next_offset)

                    if points:
                        print(f"\n[INFO] Sample content verified in Qdrant:")
                        for i, point in enumerate(points, 1):
                            payload = point.payload
                            doc_path = payload.get('doc_path', 'Unknown')
                            print(f"  {i}. Document: {os.path.basename(doc_path)}")

                            # Get a preview of the content
                            content_preview = payload.get('text_content', '')[:80] + "..." if len(payload.get('text_content', '')) > 80 else payload.get('text_content', '')
                            print(f"     Preview: {content_preview}")

                        print(f"\n[SUCCESS] 🚀 Ready for chatbot! The system can now answer questions about your textbook.")
                        return True
                    else:
                        print("[WARNING] Collection has points but couldn't retrieve samples")
                        return True

                except Exception as sample_e:
                    print(f"[INFO] Could not retrieve sample points: {sample_e}")
                    return True
            else:
                print("[ERROR] Collection exists but is still empty")
                return False

        except Exception as verify_e:
            print(f"[ERROR] Could not verify Qdrant collection: {verify_e}")
            return False

    except Exception as e:
        print(f"[ERROR] Ingestion failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    if success:
        print("\n[SUCCESS] 🎉 Content ingestion completed successfully!")
        print("[INFO] Your textbook content is now available for the chatbot!")
    else:
        print("\n[ERROR] ❌ Content ingestion failed!")
        sys.exit(1)
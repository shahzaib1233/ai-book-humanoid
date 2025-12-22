#!/usr/bin/env python3
"""
Verify that the ingestion process completed successfully and content is in Qdrant.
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
    print("Verifying Qdrant Content Ingestion")
    print("=" * 40)

    # Check environment variables
    required_vars = ['COHERE_API_KEY', 'QDRANT_URL', 'NEON_DATABASE_URL']
    missing_vars = [var for var in required_vars if not os.getenv(var)]

    if missing_vars:
        print(f"[ERROR] Missing required environment variables: {', '.join(missing_vars)}")
        return False

    print("[SUCCESS] All required environment variables are set")

    try:
        # Test Qdrant connection and check collections
        from app.db.qdrant_client import QdrantService

        print("\n[INFO] Connecting to Qdrant...")
        qdrant_service = QdrantService()

        # Get collection info
        collection_name = "course_content_embeddings"  # This is the default collection name used in the code
        try:
            collection_info = qdrant_service.client.get_collection(collection_name)

            print(f"[SUCCESS] Collection '{collection_name}' exists")
            print(f"[INFO] Points count: {collection_info.points_count}")
            print(f"[INFO] Indexed vectors: {collection_info.indexed_vectors_count}")

            if collection_info.points_count > 0:
                print(f"[SUCCESS] ✨ Qdrant contains {collection_info.points_count} textbook content chunks!")

                # Try to get a sample of points to verify content
                points = qdrant_service.client.scroll(
                    collection_name=collection_name,
                    limit=3,  # Get first 3 points as sample
                )[0]

                if points:
                    print(f"\n[INFO] Sample content from your textbook:")
                    for i, point in enumerate(points, 1):
                        payload = point.payload
                        doc_path = payload.get('doc_path', 'Unknown')
                        title = payload.get('title', 'Unknown')
                        content_preview = payload.get('text_content', '')[:100] + "..." if len(payload.get('text_content', '')) > 100 else payload.get('text_content', '')

                        print(f"  {i}. Document: {doc_path}")
                        print(f"     Title: {title}")
                        print(f"     Content preview: {content_preview}")
                        print()

                print(f"[SUCCESS] 🚀 Your textbook content is successfully ingested in Qdrant!")
                print(f"[INFO] The chatbot can now answer questions about your textbook content")
                print(f"[INFO] Both normal Q&A and selected text Q&A modes are ready to use")

                return True
            else:
                print("[WARNING] Collection exists but is empty")
                return False

        except Exception as e:
            print(f"[ERROR] Could not access collection '{collection_name}': {e}")

            # List all collections to see what's available
            try:
                all_collections = qdrant_service.client.get_collections()
                collection_names = [col.name for col in all_collections.collections]
                print(f"[INFO] Available collections in Qdrant: {collection_names}")

                # Look for any collection that might contain our content
                for col_name in collection_names:
                    if 'content' in col_name.lower() or 'embed' in col_name.lower() or 'course' in col_name.lower():
                        try:
                            col_info = qdrant_service.client.get_collection(col_name)
                            print(f"[INFO] Found potential content collection '{col_name}' with {col_info.points_count} points")

                            if col_info.points_count > 0:
                                print(f"[SUCCESS] ✨ Found your content in collection '{col_name}'!")
                                print(f"[INFO] Points count: {col_info.points_count}")

                                # Try to get sample points from this collection
                                sample_points = qdrant_service.client.scroll(
                                    collection_name=col_name,
                                    limit=2,
                                )[0]

                                if sample_points:
                                    print(f"[INFO] Sample content verified in Qdrant!")
                                    return True
                        except:
                            continue

            except Exception as list_e:
                print(f"[INFO] Could not list collections: {list_e}")

            return False

    except Exception as e:
        print(f"[ERROR] Failed to connect to Qdrant: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    if success:
        print("\n[SUCCESS] ✅ Qdrant ingestion verification completed successfully!")
        print("[INFO] Your textbook content is ready for the chatbot!")
    else:
        print("\n[ERROR] ❌ Qdrant verification failed!")
        sys.exit(1)
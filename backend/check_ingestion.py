#!/usr/bin/env python3
"""
Script to check the status of content ingestion in Qdrant.
This will verify that your textbook content has been properly indexed.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add the app directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.'))

from app.db.qdrant_client import QdrantService
from app.db.connection import get_db, init_db
from app.db.models import CourseContentChunk
from sqlalchemy.orm import Session

def main():
    print("Checking content ingestion status...")

    # Check that required environment variables are set
    required_vars = ['COHERE_API_KEY', 'QDRANT_URL', 'NEON_DATABASE_URL']
    missing_vars = [var for var in required_vars if not os.getenv(var)]

    if missing_vars:
        print(f"Error: Missing required environment variables: {', '.join(missing_vars)}")
        print("Please set these variables in your .env file")
        return

    # Initialize database
    try:
        print("Initializing database...")
        init_db()
        print("Database initialized successfully")
    except Exception as e:
        print(f"Error initializing database: {e}")
        return

    # Initialize Qdrant service
    try:
        qdrant_service = QdrantService()
        print("Qdrant service connected successfully")
    except Exception as e:
        print(f"Error connecting to Qdrant: {e}")
        return

    # Get database session
    try:
        db = next(get_db())
        print("Database connection established")
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return

    try:
        # Check Qdrant collection
        collection_name = "course_content_embeddings"
        try:
            collection_info = qdrant_service.client.get_collection(collection_name)
            print(f"\n✓ Collection '{collection_name}' exists")
            print(f"  Points count: {collection_info.points_count}")
            print(f"  Indexed vectors: {collection_info.indexed_vectors_count}")
        except Exception as e:
            print(f"\n✗ Collection '{collection_name}' does not exist or is not accessible: {e}")

        # Check database records
        try:
            chunk_count = db.query(CourseContentChunk).count()
            print(f"\n✓ Database records: {chunk_count} content chunks")

            if chunk_count > 0:
                # Show sample records
                sample_chunks = db.query(CourseContentChunk).limit(3).all()
                print(f"\nSample content chunks:")
                for i, chunk in enumerate(sample_chunks, 1):
                    print(f"  {i}. Doc: {chunk.doc_path}")
                    print(f"     Module: {chunk.module}")
                    print(f"     Headings: {' -> '.join(chunk.headings) if chunk.headings else 'None'}")
                    print(f"     Content preview: {chunk.text_content[:100]}...")
                    print()
        except Exception as e:
            print(f"\n✗ Error querying database: {e}")

        # Test search functionality
        if collection_info and collection_info.points_count > 0:
            print("Testing search functionality...")
            try:
                # Create a simple test embedding to search for similar content
                from app.services.embeddings import EmbeddingService
                embedding_service = EmbeddingService()

                # Test embedding for a common robotics concept
                test_embedding = embedding_service.create_embedding("robotics")

                # Search for similar content
                search_results = qdrant_service.search_similar(
                    query_vector=test_embedding,
                    top_k=3
                )

                print(f"  ✓ Search test successful - found {len(search_results)} similar chunks")
                if search_results:
                    print("  Sample search result:")
                    result = search_results[0]
                    payload = result.payload
                    print(f"    Doc: {payload.get('doc_path', 'Unknown')}")
                    print(f"    Score: {result.score:.3f}")
            except Exception as e:
                print(f"  ✗ Search test failed: {e}")

    except Exception as e:
        print(f"Error during status check: {e}")
        import traceback
        traceback.print_exc()

    finally:
        db.close()
        print("\nDatabase connection closed")
        print("\nIngestion status check completed!")

if __name__ == "__main__":
    main()
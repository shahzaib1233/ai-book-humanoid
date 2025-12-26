from qdrant_client import QdrantClient
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get configuration from environment
qdrant_url = os.getenv("QDRANT_URL")
qdrant_api_key = os.getenv("QDRANT_API_KEY")

# Initialize Qdrant client
if qdrant_api_key:
    client = QdrantClient(
        url=qdrant_url,
        api_key=qdrant_api_key,
        timeout=10
    )
else:
    client = QdrantClient(
        url=qdrant_url,
        timeout=10
    )

collection_name = "course_content_embeddings"

try:
    # Check if collection exists and get its info
    collection_info = client.get_collection(collection_name)
    print(f"[SUCCESS] Collection '{collection_name}' exists")
    print(f"[INFO] Points count: {collection_info.points_count}")
    print(f"[INFO] Indexed vectors: {collection_info.points_count}")

    if collection_info.points_count > 0:
        print("[SUCCESS] Qdrant collection is populated with textbook content!")

        # Get a sample of points to verify
        sample_points = client.scroll(
            collection_name=collection_name,
            limit=1,
            with_payload=True,
            with_vectors=False
        )

        if sample_points[0]:
            point = sample_points[0][0]
            print(f"[INFO] Sample document: {point.payload.get('title', 'Unknown')}")
            print(f"[INFO] Sample text preview: {point.payload.get('text_content', '')[:100]}...")
    else:
        print("[WARNING] Collection exists but is empty - need to run ingestion")

except Exception as e:
    print(f"[ERROR] Collection '{collection_name}' does not exist: {str(e)}")
    print("[INFO] You need to run the ingestion process to populate the collection")
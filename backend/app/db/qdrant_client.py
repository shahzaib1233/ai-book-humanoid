from qdrant_client import QdrantClient
from qdrant_client.http import models
from app.config import Config
from typing import List, Dict, Any
import uuid

class QdrantService:
    """Service class to manage Qdrant vector database operations."""

    def __init__(self):
        """Initialize Qdrant client with configuration."""
        if not Config.QDRANT_URL:
            raise ValueError("QDRANT_URL must be set in environment variables")

        if Config.QDRANT_API_KEY:
            self.client = QdrantClient(
                url=Config.QDRANT_URL,
                api_key=Config.QDRANT_API_KEY,
                timeout=10
            )
        else:
            # For local Qdrant instances without authentication
            self.client = QdrantClient(
                url=Config.QDRANT_URL,
                timeout=10
            )

        self.collection_name = "course_content_embeddings"
        self._ensure_collection_exists()

    def _ensure_collection_exists(self):
        """Ensure the collection exists with proper configuration."""
        try:
            # Check if collection exists
            self.client.get_collection(self.collection_name)
        except Exception:
            # Create collection if it doesn't exist
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(size=1024, distance=models.Distance.COSINE),
            )

            # Create payload index for efficient filtering
            self.client.create_payload_index(
                collection_name=self.collection_name,
                field_name="module",
                field_schema=models.PayloadSchemaType.KEYWORD
            )

    def upsert_embedding(self, point_id: uuid.UUID, vector: List[float], payload: Dict[str, Any]):
        """Upsert an embedding vector with associated payload metadata."""
        self.client.upsert(
            collection_name=self.collection_name,
            points=[
                models.PointStruct(
                    id=str(point_id),
                    vector=vector,
                    payload=payload
                )
            ]
        )

    def search_similar(self, query_vector: List[float], top_k: int = 5, filters: Dict[str, Any] = None):
        """Search for similar content based on the query vector."""
        filter_conditions = []
        if filters:
            for key, value in filters.items():
                filter_conditions.append(
                    models.FieldCondition(
                        key=key,
                        match=models.MatchValue(value=value)
                    )
                )

        search_filter = models.Filter(
            must=filter_conditions
        ) if filter_conditions else None

        # Try both API versions for compatibility
        try:
            # Newer API (qdrant-client >= 1.10.0)
            results = self.client.query_points(
                collection_name=self.collection_name,
                query=query_vector,
                limit=top_k,
                query_filter=search_filter
            )
            return results.points
        except AttributeError:
            # Older API (qdrant-client < 1.10.0)
            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_vector,
                limit=top_k,
                query_filter=search_filter
            )
            return results

    def delete_by_payload(self, payload_filter: Dict[str, Any]):
        """Delete points that match the payload filter."""
        filter_conditions = []
        for key, value in payload_filter.items():
            filter_conditions.append(
                models.FieldCondition(
                    key=key,
                    match=models.MatchValue(value=value)
                )
            )

        search_filter = models.Filter(
            must=filter_conditions
        )

        # Get points to delete first
        points_to_delete = self.client.scroll(
            collection_name=self.collection_name,
            scroll_filter=search_filter,
            limit=10000  # Adjust as needed
        )

        if points_to_delete[0]:
            point_ids = [point.id for point in points_to_delete[0]]
            self.client.delete(
                collection_name=self.collection_name,
                points_selector=models.PointIdsList(
                    points=point_ids
                )
            )
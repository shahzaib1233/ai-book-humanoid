from typing import List, Dict, Any
from app.db.qdrant_client import QdrantService
from app.services.embeddings import EmbeddingService
from app.db.connection import get_db
from app.db.models import CourseContentChunk
from sqlalchemy.orm import Session
import uuid

class RetrieverService:
    """Service class to manage content retrieval using vector search."""

    def __init__(self):
        self.qdrant_service = QdrantService()
        self.embedding_service = EmbeddingService()

    def retrieve_similar_content(self, query: str, top_k: int = 5, filters: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Retrieve similar content based on the query."""
        # Create embedding for the query
        query_embedding = self.embedding_service.create_embedding(query)

        # Search for similar content in Qdrant
        search_results = self.qdrant_service.search_similar(
            query_vector=query_embedding,
            top_k=top_k,
            filters=filters
        )

        # Format results
        retrieved_chunks = []
        for result in search_results:
            # Extract chunk information from payload
            payload = result.payload
            chunk_info = {
                'chunk_id': payload.get('chunk_id', str(result.id)),
                'doc_path': payload.get('doc_path', ''),
                'title': payload.get('title', ''),
                'headings': payload.get('headings', []),
                'text_content': payload.get('text_content', ''),
                'module': payload.get('module', ''),
                'chunk_index': payload.get('chunk_index', 0),
                'score': result.score  # Similarity score
            }
            retrieved_chunks.append(chunk_info)

        return retrieved_chunks

    def retrieve_by_document_path(self, doc_path: str, db: Session) -> List[CourseContentChunk]:
        """Retrieve all chunks for a specific document."""
        chunks = db.query(CourseContentChunk).filter(
            CourseContentChunk.doc_path == doc_path
        ).all()

        return chunks
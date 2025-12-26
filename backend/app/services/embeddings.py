import cohere
from app.config import Config
from typing import List

class EmbeddingService:
    """Service class to manage text embeddings using Cohere API."""

    def __init__(self):
        """Initialize Cohere client with API key."""
        if not Config.COHERE_API_KEY:
            raise ValueError("COHERE_API_KEY must be set in environment variables")

        self.client = cohere.Client(Config.COHERE_API_KEY)

    def create_embedding(self, text: str) -> List[float]:
        """Create embedding vector for a single text."""
        response = self.client.embed(
            texts=[text],
            model="embed-english-v3.0",
            input_type="search_document"
        )
        return response.embeddings[0]

    def create_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Create embedding vectors for multiple texts."""
        if not texts:
            return []

        response = self.client.embed(
            texts=texts,
            model="embed-english-v3.0",
            input_type="search_document"
        )
        return response.embeddings
import pytest
from unittest.mock import Mock, patch
from app.services.retriever import RetrieverService

class TestRetrieverService:
    """Unit tests for RetrieverService."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        # We'll mock the dependencies since we can't connect to actual services in unit tests
        with patch('app.services.retriever.QdrantService'), \
             patch('app.services.retriever.EmbeddingService'):
            self.retriever_service = RetrieverService()

    def test_retrieve_similar_content(self):
        """Test retrieval of similar content."""
        # Mock the dependencies
        mock_embedding = [0.1, 0.2, 0.3]
        mock_search_results = []

        self.retriever_service.embedding_service.create_embedding.return_value = mock_embedding

        # Mock a search result
        mock_result = Mock()
        mock_result.payload = {
            'chunk_id': 'chunk-123',
            'doc_path': 'docs/test.md',
            'title': 'Test Document',
            'headings': ['Heading 1', 'Subheading'],
            'text_content': 'Test content',
            'module': 'ROS2',
            'chunk_index': 0
        }
        mock_result.score = 0.85
        mock_search_results.append(mock_result)

        self.retriever_service.qdrant_service.search_similar.return_value = mock_search_results

        # Call the method
        results = self.retriever_service.retrieve_similar_content("test query", top_k=1)

        # Assertions
        assert len(results) == 1
        assert results[0]['doc_path'] == 'docs/test.md'
        assert results[0]['score'] == 0.85
        assert results[0]['text_content'] == 'Test content'

    def test_retrieve_similar_content_with_filters(self):
        """Test retrieval of similar content with filters."""
        # Mock the dependencies
        mock_embedding = [0.1, 0.2, 0.3]
        mock_search_results = []

        self.retriever_service.embedding_service.create_embedding.return_value = mock_embedding

        # Mock a search result
        mock_result = Mock()
        mock_result.payload = {
            'chunk_id': 'chunk-456',
            'doc_path': 'docs/ros2/test.md',
            'title': 'ROS2 Document',
            'headings': ['ROS2', 'Test'],
            'text_content': 'ROS2 content',
            'module': 'ROS2',
            'chunk_index': 1
        }
        mock_result.score = 0.92
        mock_search_results.append(mock_result)

        self.retriever_service.qdrant_service.search_similar.return_value = mock_search_results

        # Call the method with filters
        results = self.retriever_service.retrieve_similar_content(
            "test query",
            top_k=1,
            filters={"module": "ROS2"}
        )

        # Assertions
        assert len(results) == 1
        assert results[0]['module'] == 'ROS2'
        assert results[0]['score'] == 0.92
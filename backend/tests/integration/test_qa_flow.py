import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.connection import init_db
from unittest.mock import patch, Mock

client = TestClient(app)

class TestQaFlow:
    """Integration tests for the Q&A flow."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        # Initialize database tables
        init_db()

    @patch('app.services.generator.GeneratorService.generate_response')
    @patch('app.services.retriever.RetrieverService.retrieve_similar_content')
    def test_ask_question_success(self, mock_retrieve, mock_generate):
        """Test successful question answering flow."""
        # Mock the services
        mock_retrieve.return_value = [
            {
                'chunk_id': 'chunk-123',
                'doc_path': 'docs/ros2/introduction.md',
                'title': 'ROS2 Introduction',
                'headings': ['ROS2', 'Introduction'],
                'text_content': 'ROS2 is a flexible framework for writing robot applications.',
                'module': 'ROS2',
                'chunk_index': 0,
                'score': 0.85
            }
        ]
        mock_generate.return_value = "ROS2 is a flexible framework for writing robot applications."

        # Make request
        response = client.post(
            "/api/chat/ask",
            json={
                "question": "What is ROS2?",
                "top_k": 1
            }
        )

        # Assertions
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "ROS2 is a flexible framework" in data["data"]["answer"]
        assert len(data["data"]["citations"]) == 1
        assert data["data"]["confidence"] > 0

    @patch('app.services.generator.GeneratorService.generate_response')
    @patch('app.services.retriever.RetrieverService.retrieve_similar_content')
    def test_ask_question_no_content_found(self, mock_retrieve, mock_generate):
        """Test question answering when no relevant content is found."""
        # Mock the services
        mock_retrieve.return_value = []
        mock_generate.return_value = "No relevant content found..."

        # Make request
        response = client.post(
            "/api/chat/ask",
            json={
                "question": "What is a non-existent concept?",
                "top_k": 1
            }
        )

        # Assertions
        assert response.status_code == 200  # 200 OK, but with success=False
        data = response.json()
        assert data["success"] is False
        assert "No relevant content found" in data["message"]

    def test_ask_question_validation_error(self):
        """Test question validation error."""
        # Make request with invalid question (too short)
        response = client.post(
            "/api/chat/ask",
            json={
                "question": "Hi",  # Too short
                "top_k": 1
            }
        )

        # Assertions
        assert response.status_code == 400
        data = response.json()
        assert "Question must be at least 3 characters long" in data["detail"]

    @patch('app.services.generator.GeneratorService.generate_response')
    @patch('app.services.retriever.RetrieverService.retrieve_similar_content')
    def test_ask_question_with_filters(self, mock_retrieve, mock_generate):
        """Test question answering with module filters."""
        # Mock the services
        mock_retrieve.return_value = [
            {
                'chunk_id': 'chunk-456',
                'doc_path': 'docs/isaac/simulation.md',
                'title': 'Isaac Simulation',
                'headings': ['Isaac', 'Simulation'],
                'text_content': 'Isaac is a simulation framework.',
                'module': 'Isaac',
                'chunk_index': 0,
                'score': 0.78
            }
        ]
        mock_generate.return_value = "Isaac is a simulation framework."

        # Make request with filters
        response = client.post(
            "/api/chat/ask",
            json={
                "question": "What is Isaac?",
                "top_k": 1,
                "filters": {
                    "module": "Isaac"
                }
            }
        )

        # Assertions
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "Isaac is a simulation framework" in data["data"]["answer"]
        assert data["data"]["citations"][0]["doc_path"] == "docs/isaac/simulation.md"
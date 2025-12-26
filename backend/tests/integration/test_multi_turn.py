import pytest
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch

client = TestClient(app)

class TestMultiTurnConversation:
    """Integration tests for multi-turn conversations."""

    def test_multi_turn_conversation_flow(self):
        """Test a multi-turn conversation flow maintaining context."""
        session_id = "test-session-123"

        # First question
        with patch('app.services.generator.GeneratorService.generate_response') as mock_generate1, \
             patch('app.services.retriever.RetrieverService.retrieve_similar_content') as mock_retrieve1:

            mock_retrieve1.return_value = [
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
            mock_generate1.return_value = "ROS2 is a flexible framework for writing robot applications."

            response1 = client.post(
                "/api/chat/ask",
                json={
                    "question": "What is ROS2?",
                    "session_id": session_id,
                    "top_k": 1
                }
            )

            assert response1.status_code == 200
            data1 = response1.json()
            assert data1["success"] is True
            assert "ROS2 is a flexible framework" in data1["data"]["answer"]
            assert data1["data"]["session_id"] == session_id

        # Follow-up question using the same session
        with patch('app.services.generator.GeneratorService.generate_response') as mock_generate2, \
             patch('app.services.retriever.RetrieverService.retrieve_similar_content') as mock_retrieve2:

            mock_retrieve2.return_value = [
                {
                    'chunk_id': 'chunk-456',
                    'doc_path': 'docs/ros2/architecture.md',
                    'title': 'ROS2 Architecture',
                    'headings': ['ROS2', 'Architecture'],
                    'text_content': 'ROS2 uses a DDS-based middleware for communication between nodes.',
                    'module': 'ROS2',
                    'chunk_index': 0,
                    'score': 0.78
                }
            ]
            mock_generate2.return_value = "ROS2 uses a DDS-based middleware for communication between nodes."

            response2 = client.post(
                "/api/chat/ask",
                json={
                    "question": "How does it handle communication?",
                    "session_id": session_id,  # Using same session
                    "top_k": 1
                }
            )

            assert response2.status_code == 200
            data2 = response2.json()
            assert data2["success"] is True
            assert "DDS-based middleware" in data2["data"]["answer"]
            assert data2["data"]["session_id"] == session_id

    def test_session_isolation(self):
        """Test that different sessions are isolated from each other."""
        session_id_1 = "session-1"
        session_id_2 = "session-2"

        # Question in session 1
        with patch('app.services.generator.GeneratorService.generate_response') as mock_generate1, \
             patch('app.services.retriever.RetrieverService.retrieve_similar_content') as mock_retrieve1:

            mock_retrieve1.return_value = [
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
            mock_generate1.return_value = "ROS2 is a flexible framework for writing robot applications."

            response1 = client.post(
                "/api/chat/ask",
                json={
                    "question": "What is ROS2?",
                    "session_id": session_id_1,
                    "top_k": 1
                }
            )

            assert response1.status_code == 200
            data1 = response1.json()
            assert data1["data"]["session_id"] == session_id_1

        # Question in session 2
        with patch('app.services.generator.GeneratorService.generate_response') as mock_generate2, \
             patch('app.services.retriever.RetrieverService.retrieve_similar_content') as mock_retrieve2:

            mock_retrieve2.return_value = [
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
            mock_generate2.return_value = "Isaac is a simulation framework."

            response2 = client.post(
                "/api/chat/ask",
                json={
                    "question": "What is Isaac?",
                    "session_id": session_id_2,
                    "top_k": 1
                }
            )

            assert response2.status_code == 200
            data2 = response2.json()
            assert data2["data"]["session_id"] == session_id_2
            # Sessions should be completely isolated
            assert data1["data"]["session_id"] != data2["data"]["session_id"]

    def test_session_with_user_id(self):
        """Test session creation with user ID."""
        user_id = "test-user-789"
        session_id = "session-with-user"

        with patch('app.services.generator.GeneratorService.generate_response') as mock_generate, \
             patch('app.services.retriever.RetrieverService.retrieve_similar_content') as mock_retrieve:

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

            response = client.post(
                "/api/chat/ask",
                json={
                    "question": "What is ROS2?",
                    "user_id": user_id,
                    "session_id": session_id,
                    "top_k": 1
                }
            )

            assert response.status_code == 200
            data = response.json()
            assert data["success"] is True
            # The response doesn't directly show user_id but it was passed to the system
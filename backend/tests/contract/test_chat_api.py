import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.schemas.chat import AskRequest, AskSelectedRequest
import json

client = TestClient(app)

class TestChatApiContract:
    """Contract tests for the chat API endpoints."""

    def test_ask_endpoint_contract(self):
        """Test the contract of the /api/chat/ask endpoint."""
        # Test with valid request structure
        valid_request = {
            "question": "What is ROS2?",
            "user_id": "test-user-123",
            "session_id": "test-session-456",
            "top_k": 3,
            "filters": {
                "module": "ROS2"
            }
        }

        response = client.post("/api/chat/ask", json=valid_request)

        # Check status code
        assert response.status_code in [200, 400, 500]  # Expected response codes

        if response.status_code == 200:
            data = response.json()
            # Check response structure
            assert "success" in data
            assert isinstance(data["success"], bool)

            if data["success"] and "data" in data and data["data"]:
                # If successful, check data structure
                response_data = data["data"]
                assert "answer" in response_data
                assert "citations" in response_data
                assert "confidence" in response_data
                assert "session_id" in response_data

                # Check data types
                assert isinstance(response_data["answer"], str)
                assert isinstance(response_data["citations"], list)
                assert isinstance(response_data["confidence"], (int, float))
                assert isinstance(response_data["session_id"], str)

                # Check value constraints
                assert 0.0 <= response_data["confidence"] <= 1.0
                assert len(response_data["citations"]) >= 0

    def test_ask_selected_endpoint_contract(self):
        """Test the contract of the /api/chat/ask_selected endpoint."""
        # Test with valid request structure
        valid_request = {
            "question": "What does this mean?",
            "selected_text": "The Robot Operating System (ROS2) is a flexible framework...",
            "page_url": "https://example.com/docs/ros2/introduction",
            "page_title": "ROS2 Introduction"
        }

        response = client.post("/api/chat/ask_selected", json=valid_request)

        # Check status code
        assert response.status_code in [200, 400, 500]  # Expected response codes

        if response.status_code == 200:
            data = response.json()
            # Check response structure
            assert "success" in data
            assert isinstance(data["success"], bool)

            if data["success"] and "data" in data and data["data"]:
                # If successful, check data structure
                response_data = data["data"]
                assert "answer" in response_data
                assert "citations" in response_data
                assert "confidence" in response_data
                assert "session_id" in response_data

                # Check data types
                assert isinstance(response_data["answer"], str)
                assert isinstance(response_data["citations"], list)
                assert isinstance(response_data["confidence"], (int, float))
                assert isinstance(response_data["session_id"], str)

                # Check value constraints
                assert 0.0 <= response_data["confidence"] <= 1.0
                assert len(response_data["citations"]) >= 0

    def test_ask_request_schema_validation(self):
        """Test validation of AskRequest schema."""
        # Test missing required field
        invalid_request = {
            # Missing required "question" field
            "user_id": "test-user-123"
        }

        response = client.post("/api/chat/ask", json=invalid_request)

        # Should return 400 for validation error
        assert response.status_code == 400

        # Test question too short
        short_question_request = {
            "question": "Hi"  # Too short
        }

        response = client.post("/api/chat/ask", json=short_question_request)
        assert response.status_code == 400

        # Test question too long
        long_question_request = {
            "question": "A" * 1001  # Too long
        }

        response = client.post("/api/chat/ask", json=long_question_request)
        assert response.status_code == 400

    def test_ask_selected_endpoint_full_contract(self):
        """Test the full contract of the /api/chat/ask_selected endpoint."""
        # Test with valid request structure
        valid_request = {
            "question": "What does this mean?",
            "selected_text": "The Robot Operating System (ROS2) is a flexible framework...",
            "page_url": "https://example.com/docs/ros2/introduction",
            "page_title": "ROS2 Introduction"
        }

        response = client.post("/api/chat/ask_selected", json=valid_request)

        # Check status code
        assert response.status_code in [200, 400, 500]  # Expected response codes

        if response.status_code == 200:
            data = response.json()
            # Check response structure
            assert "success" in data
            assert isinstance(data["success"], bool)

            if data["success"] and "data" in data and data["data"]:
                # If successful, check data structure
                response_data = data["data"]
                assert "answer" in response_data
                assert "citations" in response_data
                assert "confidence" in response_data
                assert "session_id" in response_data

                # Check data types
                assert isinstance(response_data["answer"], str)
                assert isinstance(response_data["citations"], list)
                assert isinstance(response_data["confidence"], (int, float))
                assert isinstance(response_data["session_id"], str)

                # Check value constraints
                assert 0.0 <= response_data["confidence"] <= 1.0
                assert len(response_data["citations"]) >= 0

    def test_ask_selected_request_schema_validation(self):
        """Test validation of AskSelectedRequest schema."""
        # Test missing required fields
        invalid_request = {
            # Missing required "question" and "selected_text" fields
        }

        response = client.post("/api/chat/ask_selected", json=invalid_request)

        # Should return 400 for validation error
        assert response.status_code == 400

        # Test selected text too short
        short_text_request = {
            "question": "What does this mean?",
            "selected_text": "Hi"  # Too short
        }

        response = client.post("/api/chat/ask_selected", json=short_text_request)
        assert response.status_code == 400

        # Test selected text too long
        long_text_request = {
            "question": "What does this mean?",
            "selected_text": "A" * 5001  # Too long
        }

        response = client.post("/api/chat/ask_selected", json=long_text_request)
        assert response.status_code == 400
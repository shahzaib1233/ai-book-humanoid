import pytest
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch, Mock

client = TestClient(app)

class TestSelectedTextFlow:
    """Integration tests for the selected text Q&A flow."""

    def test_ask_selected_text_success(self):
        """Test successful selected text question answering flow."""
        # Mock the generator service to avoid actual API calls
        with patch('app.services.generator.GeneratorService.generate_response_from_selected_text') as mock_generate:
            mock_generate.return_value = "The selected text explains that ROS2 is a flexible framework for writing robot applications."

            # Make request
            response = client.post(
                "/api/chat/ask_selected",
                json={
                    "question": "What is ROS2?",
                    "selected_text": "The Robot Operating System (ROS2) is a flexible framework for writing robot applications.",
                    "page_url": "https://example.com/docs/ros2/introduction",
                    "page_title": "ROS2 Introduction"
                }
            )

            # Assertions
            assert response.status_code == 200
            data = response.json()
            assert data["success"] is True
            assert "ROS2 is a flexible framework" in data["data"]["answer"]
            assert len(data["data"]["citations"]) >= 0  # May have source info
            assert 0.0 <= data["data"]["confidence"] <= 1.0
            assert "session_id" in data["data"]

    def test_ask_selected_text_validation_error_short_question(self):
        """Test selected text question validation with too short question."""
        # Make request with invalid question (too short)
        response = client.post(
            "/api/chat/ask_selected",
            json={
                "question": "Hi",  # Too short
                "selected_text": "This is a longer selected text.",
                "page_url": "https://example.com/docs/test",
                "page_title": "Test Page"
            }
        )

        # Assertions
        assert response.status_code == 400
        data = response.json()
        assert "Question must be at least 3 characters long" in data["detail"]

    def test_ask_selected_text_validation_error_short_text(self):
        """Test selected text validation with too short selected text."""
        # Make request with invalid selected text (too short)
        response = client.post(
            "/api/chat/ask_selected",
            json={
                "question": "What does this mean?",
                "selected_text": "Hi",  # Too short
                "page_url": "https://example.com/docs/test",
                "page_title": "Test Page"
            }
        )

        # Assertions
        assert response.status_code == 400
        data = response.json()
        assert "Selected text must be at least 5 characters long" in data["detail"]

    def test_ask_selected_text_validation_error_long_text(self):
        """Test selected text validation with too long selected text."""
        # Make request with invalid selected text (too long)
        long_text = "A" * 5001  # Exceeds max length
        response = client.post(
            "/api/chat/ask_selected",
            json={
                "question": "What does this mean?",
                "selected_text": long_text,
                "page_url": "https://example.com/docs/test",
                "page_title": "Test Page"
            }
        )

        # Assertions
        assert response.status_code == 400
        data = response.json()
        assert "Selected text exceeds maximum length" in data["detail"]

    def test_ask_selected_text_no_info_in_selection(self):
        """Test response when information is not in the selected text."""
        with patch('app.services.generator.GeneratorService.generate_response_from_selected_text') as mock_generate:
            mock_generate.return_value = "This information is not available in the selected text. Please select different text or ask a question that can be answered from the provided selection."

            # Make request
            response = client.post(
                "/api/chat/ask_selected",
                json={
                    "question": "What is the capital of France?",
                    "selected_text": "This text is about ROS2, not geography.",
                    "page_url": "https://example.com/docs/ros2/introduction",
                    "page_title": "ROS2 Introduction"
                }
            )

            # Assertions
            assert response.status_code == 200
            data = response.json()
            assert data["success"] is True
            assert "not available in the selected text" in data["data"]["answer"].lower()
            # Confidence should be low when info is not in selection
            assert data["data"]["confidence"] < 0.5

    def test_ask_selected_text_missing_required_fields(self):
        """Test selected text request with missing required fields."""
        # Make request without required fields
        response = client.post(
            "/api/chat/ask_selected",
            json={
                # Missing both question and selected_text
            }
        )

        # Should return 400 for validation error
        assert response.status_code == 400
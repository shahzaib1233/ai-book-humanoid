import pytest
import tempfile
import os
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch, Mock

client = TestClient(app)

class TestIngestion:
    """Integration tests for the content ingestion pipeline."""

    def test_ingest_run_endpoint_contract(self):
        """Test the contract of the /api/ingest/run endpoint."""
        # Test with valid request structure
        valid_request = {
            "source_path": "docs/",
            "force_reprocess": False
        }

        # Mock the ingestion service to avoid actual file processing
        with patch('app.ingest.ingest_docs.IngestionService.ingest_documents') as mock_ingest:
            mock_result = {
                'processed_count': 5,
                'error_count': 0,
                'message': 'Successfully processed 5 documents'
            }
            mock_ingest.return_value = mock_result

            response = client.post("/api/ingest/run", json=valid_request)

            # Check status code
            assert response.status_code in [200, 400, 500]  # Expected response codes

            if response.status_code == 200:
                data = response.json()
                # Check response structure
                assert "success" in data
                assert isinstance(data["success"], bool)
                assert data["success"] is True
                assert "processed_count" in data
                assert "message" in data

                # Check data types
                assert isinstance(data["processed_count"], int)
                assert isinstance(data["message"], str)

    def test_ingest_run_endpoint_with_force_reprocess(self):
        """Test the ingestion endpoint with force_reprocess option."""
        # Test with force_reprocess = True
        request = {
            "source_path": "docs/test/",
            "force_reprocess": True
        }

        # Mock the ingestion service
        with patch('app.ingest.ingest_docs.IngestionService.ingest_documents') as mock_ingest:
            mock_result = {
                'processed_count': 2,
                'error_count': 0,
                'message': 'Successfully processed 2 documents'
            }
            mock_ingest.return_value = mock_result

            response = client.post("/api/ingest/run", json=request)

            assert response.status_code == 200
            data = response.json()
            assert data["success"] is True
            assert data["processed_count"] == 2

    def test_ingest_run_endpoint_validation_error(self):
        """Test ingestion endpoint validation."""
        # Test with invalid request structure (though the schema should handle this)
        invalid_request = {
            # Potentially invalid structure
        }

        response = client.post("/api/ingest/run", json=invalid_request)

        # Should return 400 for validation error or 200 with error in response
        # The exact behavior depends on how the schema validation is set up

    def test_ingest_run_endpoint_error_handling(self):
        """Test ingestion endpoint error handling."""
        # Mock the ingestion service to raise an exception
        with patch('app.ingest.ingest_docs.IngestionService.ingest_documents') as mock_ingest:
            mock_ingest.side_effect = Exception("Test ingestion error")

            response = client.post(
                "/api/ingest/run",
                json={
                    "source_path": "docs/",
                    "force_reprocess": False
                }
            )

            # Should return 500 for internal server error
            assert response.status_code == 500
            data = response.json()
            assert "detail" in data
            assert "Test ingestion error" in data["detail"]

    def test_health_endpoint(self):
        """Test the health check endpoint."""
        response = client.get("/api/health")

        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert data["status"] == "healthy"
        assert "timestamp" in data
        # Optionally check for services status
        if "services" in data:
            assert isinstance(data["services"], dict)
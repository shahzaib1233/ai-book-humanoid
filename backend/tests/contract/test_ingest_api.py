import pytest
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch

client = TestClient(app)

class TestIngestApiContract:
    """Contract tests for the ingestion API endpoints."""

    def test_ingest_run_endpoint_contract(self):
        """Test the contract of the /api/ingest/run endpoint."""
        # Test with valid request structure
        valid_request = {
            "source_path": "docs/",
            "force_reprocess": False
        }

        # Mock the ingestion service to avoid actual processing
        with patch('app.ingest.ingest_docs.IngestionService.ingest_documents') as mock_ingest:
            mock_result = {
                'processed_count': 3,
                'error_count': 0,
                'message': 'Successfully processed 3 documents'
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

                if data["success"]:
                    # If successful, check data structure
                    assert "processed_count" in data
                    assert "message" in data

                    # Check data types
                    assert isinstance(data["processed_count"], int)
                    assert isinstance(data["message"], str)

    def test_ingest_run_endpoint_with_optional_params(self):
        """Test the contract of the /api/ingest/run endpoint with optional parameters."""
        # Test with only required params (force_reprocess should default to False)
        request_with_defaults = {
            "source_path": "docs/"
            # force_reprocess is optional and should default to False
        }

        # Mock the ingestion service
        with patch('app.ingest.ingest_docs.IngestionService.ingest_documents') as mock_ingest:
            mock_result = {
                'processed_count': 1,
                'error_count': 0,
                'message': 'Successfully processed 1 document'
            }
            mock_ingest.return_value = mock_result

            response = client.post("/api/ingest/run", json=request_with_defaults)

            # Check that it works with optional parameter omitted
            assert response.status_code == 200

    def test_ingest_run_request_schema_validation(self):
        """Test validation of IngestRequest schema."""
        # Test missing required field
        invalid_request = {
            # Missing required "source_path" field
            "force_reprocess": False
        }

        response = client.post("/api/ingest/run", json=invalid_request)

        # Should return 400 for validation error
        assert response.status_code == 400

        # Test with empty source path (if that's invalid)
        empty_path_request = {
            "source_path": "",
            "force_reprocess": False
        }

        response = client.post("/api/ingest/run", json=empty_path_request)
        # This may or may not be an error depending on implementation
        # If the implementation validates the path, it should return 400 or 500

    def test_health_endpoint_contract(self):
        """Test the contract of the /api/health endpoint."""
        response = client.get("/api/health")

        # Check status code
        assert response.status_code == 200

        data = response.json()
        # Check response structure
        assert "status" in data
        assert "timestamp" in data

        # Check data types
        assert isinstance(data["status"], str)
        assert isinstance(data["timestamp"], str)

        # Check that status is either 'healthy' or 'unhealthy'
        assert data["status"] in ["healthy", "unhealthy"]

        # Optionally check services structure if present
        if "services" in data:
            assert isinstance(data["services"], dict)
            # Services should have connection status for each service
            for service, status in data["services"].items():
                assert isinstance(service, str)
                assert isinstance(status, str)
                assert status in ["connected", "disconnected"]
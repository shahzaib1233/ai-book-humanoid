from pydantic import BaseModel, Field
from typing import Optional
from app.schemas.base import BaseResponse

class IngestRequest(BaseModel):
    """Request schema for triggering content ingestion."""
    source_path: Optional[str] = Field("docs/", description="Path to source documentation (default: docs/)")
    force_reprocess: Optional[bool] = Field(False, description="Whether to reprocess content even if unchanged (default: false)")

class IngestResponse(BaseResponse):
    """Response schema for ingestion operations."""
    processed_count: Optional[int] = Field(None, description="Number of documents processed")
    message: Optional[str] = Field(None, description="Human-readable status message")

class HealthResponse(BaseModel):
    """Response schema for health check."""
    status: str = Field(..., description="Health status of the service")
    timestamp: str = Field(..., description="Timestamp of the health check")
    services: Optional[dict] = Field(None, description="Status of dependent services")
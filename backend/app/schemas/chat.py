from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from app.schemas.base import BaseResponse
import uuid

class AskRequest(BaseModel):
    """Request schema for asking questions about course content."""
    question: str = Field(..., description="The question to be answered", min_length=1, max_length=1000)
    user_id: Optional[str] = Field(None, description="Optional user identifier")
    session_id: Optional[str] = Field(None, description="Optional session identifier for conversation continuity")
    top_k: Optional[int] = Field(5, description="Number of top results to retrieve", ge=1, le=20)
    filters: Optional[Dict[str, Any]] = Field(None, description="Optional filters for content retrieval")

class AskResponse(BaseModel):
    """Response schema for chat answers with citations."""
    answer: str = Field(..., description="The generated answer to the question")
    citations: List[Dict[str, Any]] = Field(..., description="List of sources used in the answer")
    confidence: float = Field(..., description="Confidence score for the answer", ge=0.0, le=1.0)
    session_id: Optional[str] = Field(None, description="Session identifier for conversation continuity")

class AskSelectedRequest(BaseModel):
    """Request schema for asking questions about selected text."""
    question: str = Field(..., description="The question about the selected text", min_length=1, max_length=1000)
    selected_text: str = Field(..., description="The text that was selected by the user", min_length=1, max_length=5000)
    page_url: Optional[str] = Field(None, description="Optional URL of the page where text was selected")
    page_title: Optional[str] = Field(None, description="Optional title of the page where text was selected")

class ChatResponse(BaseResponse):
    """Standard response for chat operations."""
    data: Optional[AskResponse] = None
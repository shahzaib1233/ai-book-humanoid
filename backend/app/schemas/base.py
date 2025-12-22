from pydantic import BaseModel
from typing import Optional
import uuid

class BaseResponse(BaseModel):
    """Base response model with standard fields."""
    success: bool
    message: Optional[str] = None

class BaseRequest(BaseModel):
    """Base request model with standard fields."""
    request_id: Optional[str] = None
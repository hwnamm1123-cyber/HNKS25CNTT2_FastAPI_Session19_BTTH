from pydantic import BaseModel, Field
from typing import TypeVar, Generic, Any
from datetime import datetime, timezone

T = TypeVar("T")

class StandaradResponse(BaseModel, Generic[T]):
    status_code: int 
    message: str 
    error: str | list[dict[str, Any]] | None 
    data: T | None 
    request: str 
    timestamp: datetime = Field(default=datetime.now(timezone.utc))
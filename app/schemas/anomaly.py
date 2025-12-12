from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime
from typing import Optional
from enum import Enum

class AnomalyStatus(str, Enum):
    ACKNOWLEDGED = "ACKNOWLEDGED"
    CANCELED = "CANCELED"

class AnomalyCreate(BaseModel):
    oc_id: str = Field(..., example="OC1234")
    address_id: str = Field(..., example="ADDR5678")
    description: str = Field(..., example="Incorrect address mapping")

class AnomalyResponse(BaseModel):
    id: UUID
    oc_id: str
    address_id: str
    description: str
    status: AnomalyStatus
    created_at: datetime

class ErrorResponse(BaseModel):
    code: int
    message: str
    details: Optional[str] = None

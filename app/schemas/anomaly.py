from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime
from typing import Optional
from app.domain.anomaly import AnomalyStatus


class AnomalyCreate(BaseModel):
    """
    Input model for creating an anomaly.
    """

    oc_id: str = Field(
        ...,
        min_length=3,
        max_length=32,
        example="OC1234",
        description="Operator Commercial ID",
    )
    address_id: str = Field(
        ..., min_length=3, max_length=64, example="ADDR5678", description="Address ID"
    )
    description: str = Field(
        ...,
        min_length=5,
        max_length=256,
        example="Incorrect address mapping",
        description="Description of the anomaly",
    )


class AnomalyResponse(BaseModel):
    """
    Output model for returning anomaly details.
    """

    id: UUID
    oc_id: str
    address_id: str
    description: str
    status: AnomalyStatus
    created_at: datetime


class ErrorResponse(BaseModel):
    """
    Standardized error response model.
    """

    code: int
    message: str
    details: Optional[str] = None

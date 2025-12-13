
from fastapi import APIRouter, status, Request, Depends
from app.schemas.anomaly import AnomalyCreate, AnomalyResponse, ErrorResponse
from app.services.anomaly_service import AnomalyService
from app.repositories.anomaly_repository import AnomalyRepository
from uuid import UUID
from app.core.exceptions import NotFoundException, ConflictException


"""
Anomaly API router for Interop OI Anomalie d'Adresse.
Provides endpoints to create, fetch, and cancel anomalies.
"""
router = APIRouter()

repo_instance = AnomalyRepository()
def get_service():
    """Dependency injector for AnomalyService with shared repository."""
    return AnomalyService(repo=repo_instance)

@router.post("/", response_model=AnomalyResponse, status_code=status.HTTP_201_CREATED)
async def create_anomaly(anomaly: AnomalyCreate, request: Request, service: AnomalyService = Depends(get_service)):
    """
    Create a new anomaly. Status is set to ACKNOWLEDGED.
    Args:
        anomaly: AnomalyCreate input model.
        request: FastAPI request object.
        service: Injected AnomalyService.
    Returns:
        AnomalyResponse with created anomaly details.
    """
    created = service.create_anomaly(anomaly)
    return created

@router.get("/{anomaly_id}", response_model=AnomalyResponse)
async def get_anomaly(anomaly_id: UUID, request: Request, service: AnomalyService = Depends(get_service)):
    """
    Fetch an anomaly by its ID.
    Args:
        anomaly_id: UUID of the anomaly.
        request: FastAPI request object.
        service: Injected AnomalyService.
    Returns:
        AnomalyResponse with anomaly details.
    """
    anomaly = service.get_anomaly(anomaly_id)
    return anomaly

@router.post("/{anomaly_id}/cancel", response_model=AnomalyResponse, responses={409: {"model": ErrorResponse}})
async def cancel_anomaly(anomaly_id: UUID, request: Request, service: AnomalyService = Depends(get_service)):
    """
    Cancel an anomaly if its status is ACKNOWLEDGED. Transition to CANCELED.
    Args:
        anomaly_id: UUID of the anomaly.
        request: FastAPI request object.
        service: Injected AnomalyService.
    Returns:
        AnomalyResponse with updated anomaly details.
    Raises:
        ConflictException if transition is not allowed.
    """
    anomaly = service.cancel_anomaly(anomaly_id)
    return anomaly

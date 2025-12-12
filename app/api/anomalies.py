from fastapi import APIRouter, HTTPException, status, Request
from app.schemas.anomaly import AnomalyCreate, AnomalyResponse, ErrorResponse
from app.services.anomaly_service import AnomalyService
from uuid import UUID

router = APIRouter()
service = AnomalyService()

@router.post("/", response_model=AnomalyResponse, status_code=status.HTTP_201_CREATED)
def create_anomaly(anomaly: AnomalyCreate, request: Request):
    created = service.create_anomaly(anomaly)
    return created

@router.get("/{anomaly_id}", response_model=AnomalyResponse)
def get_anomaly(anomaly_id: UUID, request: Request):
    anomaly = service.get_anomaly(anomaly_id)
    if not anomaly:
        raise HTTPException(status_code=404, detail="Anomaly not found")
    return anomaly

@router.post("/{anomaly_id}/cancel", response_model=AnomalyResponse, responses={409: {"model": ErrorResponse}})
def cancel_anomaly(anomaly_id: UUID, request: Request):
    try:
        anomaly = service.cancel_anomaly(anomaly_id)
        return anomaly
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

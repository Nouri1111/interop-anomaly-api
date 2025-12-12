from uuid import UUID
from app.domain.anomaly import Anomaly, AnomalyStatus
from app.domain.state_machine import AnomalyStateMachine
from app.repositories.anomaly_repository import AnomalyRepository
from app.schemas.anomaly import AnomalyCreate, AnomalyResponse
from fastapi import HTTPException

class AnomalyService:
    def __init__(self):
        self.repo = AnomalyRepository()

    def create_anomaly(self, data: AnomalyCreate) -> AnomalyResponse:
        anomaly = Anomaly(
            oc_id=data.oc_id,
            address_id=data.address_id,
            description=data.description,
            status=AnomalyStatus.ACKNOWLEDGED
        )
        self.repo.add(anomaly)
        return self._to_response(anomaly)

    def get_anomaly(self, anomaly_id: UUID) -> AnomalyResponse:
        anomaly = self.repo.get(anomaly_id)
        if not anomaly:
            return None
        return self._to_response(anomaly)

    def cancel_anomaly(self, anomaly_id: UUID) -> AnomalyResponse:
        anomaly = self.repo.get(anomaly_id)
        if not anomaly:
            raise ValueError("Anomaly not found")
        if not AnomalyStateMachine.can_cancel(anomaly.status):
            raise ValueError(f"Cannot cancel anomaly in status {anomaly.status}")
        anomaly.status = AnomalyStatus.CANCELED
        self.repo.update(anomaly)
        return self._to_response(anomaly)

    def _to_response(self, anomaly: Anomaly) -> AnomalyResponse:
        return AnomalyResponse(
            id=anomaly.id,
            oc_id=anomaly.oc_id,
            address_id=anomaly.address_id,
            description=anomaly.description,
            status=anomaly.status,
            created_at=anomaly.created_at
        )

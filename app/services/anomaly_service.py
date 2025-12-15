from uuid import UUID
from app.domain.anomaly import Anomaly, AnomalyStatus
from app.domain.state_machine import AnomalyStateMachine
from app.repositories.anomaly_repository import AnomalyRepository
from app.schemas.anomaly import AnomalyCreate, AnomalyResponse

from app.core.exceptions import NotFoundException, ConflictException


class AnomalyService:
    """
    Service layer for anomaly business logic and state transitions.
    Handles creation, retrieval, and cancellation of anomalies.
    """

    def __init__(self, repo: AnomalyRepository = None):
        """Initialize the service with an in-memory repository."""
        self.repo = repo or AnomalyRepository()

    def create_anomaly(self, data: AnomalyCreate) -> AnomalyResponse:
        """
        Create a new anomaly with status ACKNOWLEDGED.
        Args:
            data: AnomalyCreate input model.
        Returns:
            AnomalyResponse with created anomaly details.
        """
        anomaly = Anomaly(
            oc_id=data.oc_id,
            address_id=data.address_id,
            description=data.description,
            status=AnomalyStatus.ACKNOWLEDGED,
        )
        self.repo.add(anomaly)
        return self._to_response(anomaly)

    def get_anomaly(self, anomaly_id: UUID) -> AnomalyResponse:
        """
        Retrieve an anomaly by its UUID.
        Args:
            anomaly_id: UUID of the anomaly.
        Returns:
            AnomalyResponse with anomaly details.
        Raises:
            NotFoundException: if anomaly does not exist.
        """
        anomaly = self.repo.get(anomaly_id)
        if not anomaly:
            raise NotFoundException("Anomaly not found")
        return self._to_response(anomaly)

    def cancel_anomaly(self, anomaly_id: UUID) -> AnomalyResponse:
        """
        Cancel an anomaly if its status is ACKNOWLEDGED.
        Args:
            anomaly_id: UUID of the anomaly.
        Returns:
            AnomalyResponse with updated anomaly details.
        Raises:
            NotFoundException: if anomaly does not exist.
            ConflictException: if status transition is not allowed.
        """
        anomaly = self.repo.get(anomaly_id)
        if not anomaly:
            raise NotFoundException("Anomaly not found")
        if not AnomalyStateMachine.can_cancel(anomaly.status):
            raise ConflictException(f"Cannot cancel anomaly in status {anomaly.status}")
        anomaly.status = AnomalyStatus.CANCELED
        self.repo.update(anomaly)
        return self._to_response(anomaly)

    def _to_response(self, anomaly: Anomaly) -> AnomalyResponse:
        """Convert domain Anomaly to API response model."""
        return AnomalyResponse(
            id=anomaly.id,
            oc_id=anomaly.oc_id,
            address_id=anomaly.address_id,
            description=anomaly.description,
            status=anomaly.status,
            created_at=anomaly.created_at,
        )

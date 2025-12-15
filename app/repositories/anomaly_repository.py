from typing import Dict, Optional
from uuid import UUID
from app.domain.anomaly import Anomaly


class AnomalyRepository:
    def __init__(self):
        self._anomalies: Dict[UUID, Anomaly] = {}

    def add(self, anomaly: Anomaly) -> Anomaly:
        self._anomalies[anomaly.id] = anomaly
        return anomaly

    def get(self, anomaly_id: UUID) -> Optional[Anomaly]:
        return self._anomalies.get(anomaly_id)

    def update(self, anomaly: Anomaly) -> Anomaly:
        self._anomalies[anomaly.id] = anomaly
        return anomaly

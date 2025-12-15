from enum import Enum
from uuid import UUID
from datetime import datetime
from typing import Optional


class AnomalyStatus(str, Enum):
    ACKNOWLEDGED = "ACKNOWLEDGED"
    CANCELED = "CANCELED"


class Anomaly:
    def __init__(
        self,
        oc_id: str,
        address_id: str,
        description: str,
        status: AnomalyStatus = AnomalyStatus.ACKNOWLEDGED,
        id: Optional[UUID] = None,
        created_at: Optional[datetime] = None,
    ):
        from uuid import uuid4

        self.id = id or uuid4()
        self.oc_id = oc_id
        self.address_id = address_id
        self.description = description
        self.status = status
        self.created_at = created_at or datetime.utcnow()

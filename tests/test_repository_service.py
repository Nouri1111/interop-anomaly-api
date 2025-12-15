from app.domain.anomaly import Anomaly, AnomalyStatus
from app.repositories.anomaly_repository import AnomalyRepository
from app.services.anomaly_service import AnomalyService
from app.schemas.anomaly import AnomalyCreate
from uuid import uuid4

def test_repository_add_and_get():
    repo = AnomalyRepository()
    anomaly = Anomaly(oc_id="OCX12", address_id="ADDRX12", description="valid description")
    repo.add(anomaly)
    fetched = repo.get(anomaly.id)
    assert fetched is anomaly

def test_service_create_and_get():
    service = AnomalyService()
    data = AnomalyCreate(oc_id="OCY12", address_id="ADDRY12", description="valid description")
    created = service.create_anomaly(data)
    fetched = service.get_anomaly(created.id)
    assert fetched.id == created.id
    assert fetched.status == AnomalyStatus.ACKNOWLEDGED

def test_service_cancel_happy_path():
    service = AnomalyService()
    data = AnomalyCreate(oc_id="OCZ12", address_id="ADDRZ12", description="valid description")
    created = service.create_anomaly(data)
    canceled = service.cancel_anomaly(created.id)
    assert canceled.status == AnomalyStatus.CANCELED

import pytest

def test_service_cancel_invalid_transition():
    service = AnomalyService()
    data = AnomalyCreate(oc_id="OCW12", address_id="ADDRW12", description="valid description")
    created = service.create_anomaly(data)
    service.cancel_anomaly(created.id)
    from app.core.exceptions import ConflictException
    with pytest.raises(ConflictException):
        service.cancel_anomaly(created.id)

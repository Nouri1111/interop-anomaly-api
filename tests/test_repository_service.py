from app.domain.anomaly import Anomaly, AnomalyStatus
from app.repositories.anomaly_repository import AnomalyRepository
from app.services.anomaly_service import AnomalyService
from app.schemas.anomaly import AnomalyCreate
from uuid import uuid4

def test_repository_add_and_get():
    repo = AnomalyRepository()
    anomaly = Anomaly(oc_id="OCX", address_id="ADDRX", description="desc")
    repo.add(anomaly)
    fetched = repo.get(anomaly.id)
    assert fetched is anomaly

def test_service_create_and_get():
    service = AnomalyService()
    data = AnomalyCreate(oc_id="OCY", address_id="ADDRY", description="desc")
    created = service.create_anomaly(data)
    fetched = service.get_anomaly(created.id)
    assert fetched.id == created.id
    assert fetched.status == AnomalyStatus.ACKNOWLEDGED

def test_service_cancel_happy_path():
    service = AnomalyService()
    data = AnomalyCreate(oc_id="OCZ", address_id="ADDRZ", description="desc")
    created = service.create_anomaly(data)
    canceled = service.cancel_anomaly(created.id)
    assert canceled.status == AnomalyStatus.CANCELED

import pytest

def test_service_cancel_invalid_transition():
    service = AnomalyService()
    data = AnomalyCreate(oc_id="OCW", address_id="ADDRW", description="desc")
    created = service.create_anomaly(data)
    service.cancel_anomaly(created.id)
    with pytest.raises(ValueError):
        service.cancel_anomaly(created.id)

from fastapi import FastAPI
from app.api.anomalies import router as anomalies_router
from app.core.logging import setup_logging
from app.core.correlation_id import CorrelationIdMiddleware

setup_logging()

app = FastAPI(title="Interop OI Anomalie d'Adresse API", version="1.0.0")
app.add_middleware(CorrelationIdMiddleware)
app.include_router(anomalies_router, prefix="/anomalies", tags=["Anomalies"])

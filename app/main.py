from fastapi import FastAPI
from app.api.anomalies import router as anomalies_router
from app.core.logging import setup_logging
from app.core.correlation_id import CorrelationIdMiddleware
from app.core.exceptions import (
    NotFoundException,
    ConflictException,
    not_found_exception_handler,
    conflict_exception_handler,
    http_exception_handler,
    validation_exception_handler,
)
from fastapi.exceptions import RequestValidationError, HTTPException

setup_logging()

app = FastAPI(title="Interop OI Anomalie d'Adresse API", version="1.0.0")
app.add_middleware(CorrelationIdMiddleware)
app.include_router(anomalies_router, prefix="/anomalies", tags=["Anomalies"])

# Exception handlers
app.add_exception_handler(NotFoundException, not_found_exception_handler)
app.add_exception_handler(ConflictException, conflict_exception_handler)
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)

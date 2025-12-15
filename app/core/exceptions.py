from fastapi import status
from fastapi.responses import JSONResponse
from fastapi.requests import Request
from fastapi.exception_handlers import RequestValidationError
from fastapi.exceptions import HTTPException
from typing import Optional


class NotFoundException(Exception):
    """
    Exception for resources not found (404).
    """

    def __init__(
        self, message: str = "Resource not found", details: Optional[str] = None
    ):
        self.message = message
        self.details = details


class ConflictException(Exception):
    """
    Exception for conflict errors (409).
    """

    def __init__(self, message: str = "Conflict", details: Optional[str] = None):
        self.message = message
        self.details = details


def not_found_exception_handler(request: Request, exc: NotFoundException):
    """
    Handler for NotFoundException, returns 404 JSON error.
    """
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"code": 404, "message": exc.message, "details": exc.details},
    )


def conflict_exception_handler(request: Request, exc: ConflictException):
    """
    Handler for ConflictException, returns 409 JSON error.
    """
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"code": 409, "message": exc.message, "details": exc.details},
    )


def http_exception_handler(request: Request, exc: HTTPException):
    """
    Handler for FastAPI HTTPException, returns JSON error.
    """
    return JSONResponse(
        status_code=exc.status_code,
        content={"code": exc.status_code, "message": exc.detail, "details": None},
    )


def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Handler for request validation errors, returns 422 JSON error.
    """
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "code": 422,
            "message": "Validation error",
            "details": exc.errors(),
        },
    )

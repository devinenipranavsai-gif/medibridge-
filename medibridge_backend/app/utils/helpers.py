"""
Utility Helpers and Response Envelopes
"""
from typing import Any, Dict, Optional
from fastapi.responses import JSONResponse
from fastapi import status


def success_envelope(data: Any, message: str = "Operation completed successfully", meta: Optional[Dict] = None) -> Dict[str, Any]:
    """Uniform API success envelope."""
    payload = {
        "success": True,
        "message": message,
        "data": data
    }
    if meta is not None:
        payload["meta"] = meta
    return payload


def error_envelope(message: str, error_code: str = "GENERIC_ERROR", details: Optional[Any] = None) -> Dict[str, Any]:
    """Uniform API error envelope."""
    return {
        "success": False,
        "message": message,
        "error_code": error_code,
        "details": details
    }


def error_response(
    status_code: int,
    message: str,
    error_code: str = "REQUEST_FAILED",
    details: Optional[Any] = None
) -> JSONResponse:
    """Returns a standardized JSON error response."""
    return JSONResponse(
        status_code=status_code,
        content=error_envelope(message=message, error_code=error_code, details=details)
    )

import httpx
from fastapi import HTTPException

from .types.http_bad_request_error import HttpBadRequestError


def error_handler(exception: Exception) -> HTTPException:
    if isinstance(exception, HttpBadRequestError):
        raise HTTPException(
            status_code=exception.status_code,
            detail=exception.message
        )

    if isinstance(exception, httpx.HTTPStatusError):
        detail = exception.response.text
        try:
            detail = exception.response.json()["error"]["message"]
        except Exception:
            pass
        raise HTTPException(status_code=502, detail=detail)

    if isinstance(exception, httpx.TimeoutException):
        raise HTTPException(
            status_code=504,
            detail="Gemini API timeout"
        )

    raise HTTPException(
        status_code=500,
        detail=str(exception) or "Internal server error"
    )

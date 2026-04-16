from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.exceptions import DomainError


async def domain_error_handler(_: Request, exc: DomainError) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content={
            "success": False,
            "error": {
                "code": exc.code,
                "message": str(exc),
                "details": exc.details,
            },
        },
    )

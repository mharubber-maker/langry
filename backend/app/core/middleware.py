import logging
from time import perf_counter

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from app.shared.utils import generate_uuid

logger = logging.getLogger(__name__)
audit_logger = logging.getLogger("security.audit")

_SECURITY_STATUS_CODES = {401, 403, 429}


class RequestContextMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):  # type: ignore[no-untyped-def]
        request_id = generate_uuid()
        started_at = perf_counter()
        response = await call_next(request)
        elapsed_ms = round((perf_counter() - started_at) * 1000, 2)

        log_extra = {
            "request_id": request_id,
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "elapsed_ms": elapsed_ms,
            "client": request.client.host if request.client else "unknown",
        }

        if response.status_code in _SECURITY_STATUS_CODES:
            event_map = {
                401: "http.unauthorized",
                403: "http.forbidden",
                429: "http.rate_limited",
            }
            audit_logger.warning(
                event_map[response.status_code],
                extra=log_extra,
            )
        else:
            logger.info("request.completed", extra=log_extra)

        response.headers["X-Request-Id"] = request_id
        response.headers["X-Response-Time-Ms"] = str(elapsed_ms)
        response.headers["X-App-Context"] = "langry-erp"
        return response

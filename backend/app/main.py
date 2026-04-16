from fastapi import FastAPI

from app.api.errors import domain_error_handler
from app.api.router import api_router
from app.core.config import get_settings
from app.core.exceptions import DomainError
from app.core.lifespan import lifespan
from app.core.logging import configure_logging
from app.core.middleware import RequestContextMiddleware

settings = get_settings()
configure_logging(settings.log_level)

app = FastAPI(title=settings.app_name, debug=settings.app_debug, lifespan=lifespan)
app.add_middleware(RequestContextMiddleware)
app.add_exception_handler(DomainError, domain_error_handler)
app.include_router(api_router, prefix="/api/v1")

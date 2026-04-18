import logging
from collections.abc import Callable

from fastapi import Depends, Header, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.config import Settings, get_settings
from app.core.security import UserContext, build_user_context

auth_scheme = HTTPBearer(auto_error=False)
audit_logger = logging.getLogger("security.audit")


def get_app_settings() -> Settings:
    return get_settings()


def _verify_api_token(
    credentials: HTTPAuthorizationCredentials | None,
    settings: Settings,
    request: Request,
) -> None:
    configured_tokens = settings.parsed_api_tokens()
    if not configured_tokens:
        audit_logger.critical(
            "auth.misconfiguration",
            extra={"event": "no_api_tokens_configured", "path": str(request.url.path)},
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="API_TOKENS must be configured.",
        )

    if not credentials or credentials.scheme.lower() != "bearer":
        audit_logger.warning(
            "auth.failure",
            extra={
                "event": "missing_bearer_token",
                "path": str(request.url.path),
                "method": request.method,
                "client": request.client.host if request.client else "unknown",
            },
        )
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Bearer token is required.",
        )

    if credentials.credentials not in configured_tokens:
        audit_logger.warning(
            "auth.failure",
            extra={
                "event": "invalid_api_token",
                "path": str(request.url.path),
                "method": request.method,
                "client": request.client.host if request.client else "unknown",
            },
        )
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API token.",
        )


def get_current_user(
    request: Request,
    credentials: HTTPAuthorizationCredentials | None = Depends(auth_scheme),
    x_user_id: str | None = Header(default=None),
    x_roles: str | None = Header(default=None),
    x_branch_id: str | None = Header(default=None),
) -> UserContext:
    settings = get_settings()
    _verify_api_token(credentials, settings, request)

    try:
        user = build_user_context(settings, x_user_id, x_roles, x_branch_id)
        audit_logger.info(
            "auth.success",
            extra={
                "event": "user_authenticated",
                "user_id": user.user_id,
                "roles": user.role_codes,
                "path": str(request.url.path),
                "method": request.method,
            },
        )
        return user
    except ValueError as exc:
        audit_logger.warning(
            "auth.failure",
            extra={
                "event": "missing_user_id",
                "path": str(request.url.path),
                "method": request.method,
                "client": request.client.host if request.client else "unknown",
            },
        )
        raise HTTPException(status_code=401, detail=str(exc)) from exc


def require_permission(permission_code: str) -> Callable[[UserContext], UserContext]:
    def dependency(
        request: Request,
        user: UserContext = Depends(get_current_user),
    ) -> UserContext:
        if not user.has_permission(permission_code):
            audit_logger.warning(
                "authz.denied",
                extra={
                    "event": "permission_denied",
                    "user_id": user.user_id,
                    "roles": user.role_codes,
                    "required_permission": permission_code,
                    "path": str(request.url.path),
                    "method": request.method,
                },
            )
            raise HTTPException(
                status_code=403,
                detail=f"Missing permission: {permission_code}",
            )
        return user

    return dependency

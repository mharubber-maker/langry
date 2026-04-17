from collections.abc import Callable

from fastapi import Depends, Header, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.config import Settings, get_settings
from app.core.security import UserContext, build_user_context

auth_scheme = HTTPBearer(auto_error=False)


def get_app_settings() -> Settings:
    return get_settings()


def _verify_api_token(
    credentials: HTTPAuthorizationCredentials | None,
    settings: Settings,
) -> None:
    configured_tokens = settings.parsed_api_tokens()
    if not configured_tokens:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="API_TOKENS must be configured.",
        )

    if not credentials or credentials.scheme.lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Bearer token is required.",
        )

    if credentials.credentials not in configured_tokens:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API token.",
        )


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(auth_scheme),
    x_user_id: str | None = Header(default=None),
    x_roles: str | None = Header(default=None),
    x_branch_id: str | None = Header(default=None),
) -> UserContext:
    settings = get_settings()
    _verify_api_token(credentials, settings)

    try:
        return build_user_context(settings, x_user_id, x_roles, x_branch_id)
    except ValueError as exc:
        raise HTTPException(status_code=401, detail=str(exc)) from exc


def require_permission(permission_code: str) -> Callable[[UserContext], UserContext]:
    def dependency(user: UserContext = Depends(get_current_user)) -> UserContext:
        if not user.has_permission(permission_code):
            raise HTTPException(
                status_code=403,
                detail=f"Missing permission: {permission_code}",
            )
        return user

    return dependency

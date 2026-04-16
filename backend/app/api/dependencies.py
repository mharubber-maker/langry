from collections.abc import Callable

from fastapi import Depends, Header, HTTPException

from app.core.config import Settings, get_settings
from app.core.security import UserContext, build_user_context


def get_app_settings() -> Settings:
    return get_settings()


def get_current_user(
    x_user_id: str | None = Header(default=None),
    x_roles: str | None = Header(default=None),
    x_branch_id: str | None = Header(default=None),
) -> UserContext:
    try:
        return build_user_context(get_settings(), x_user_id, x_roles, x_branch_id)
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

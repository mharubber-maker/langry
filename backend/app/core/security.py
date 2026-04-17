from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from app.core.config import Settings


@dataclass(slots=True)
class UserContext:
    user_id: str
    role_codes: list[str]
    branch_id: str | None = None
    permissions: set[str] = field(default_factory=set)

    def has_any_role(self, *roles: str) -> bool:
        return any(role in self.role_codes for role in roles)

    def has_permission(self, permission_code: str) -> bool:
        return permission_code in self.permissions or "system:*" in self.permissions


ROLE_PERMISSION_MAP: dict[str, set[str]] = {
    "admin": {
        "system:*",
    },
    "ops": {
        "master_data:read",
        "master_data:write",
        "inventory:read",
        "inventory:write",
        "production:read",
        "production:write",
    },
    "finance": {
        "master_data:read",
        "accounting:read",
        "accounting:write",
        "posting_profiles:read",
        "posting_profiles:write",
    },
    "sales": {
        "master_data:read",
        "sales:read",
        "sales:write",
    },
    "procurement": {
        "master_data:read",
        "purchasing:read",
        "purchasing:write",
    },
}


def build_user_context(
    settings: "Settings | Any",
    user_id: str | None,
    roles_header: str | None,
    branch_id: str | None,
) -> UserContext:
    if (
        not user_id
        and settings.app_env == "development"
        and getattr(settings, "allow_insecure_dev_auth", False)
    ):
        return UserContext(
            user_id="dev-admin",
            role_codes=["admin"],
            branch_id=branch_id,
            permissions=set(ROLE_PERMISSION_MAP["admin"]),
        )

    if not user_id:
        raise ValueError("Authenticated user id is required.")

    role_codes = [role.strip() for role in (roles_header or "").split(",") if role.strip()]
    permissions: set[str] = set()
    for role in role_codes:
        permissions.update(ROLE_PERMISSION_MAP.get(role, set()))

    return UserContext(
        user_id=user_id,
        role_codes=role_codes,
        branch_id=branch_id,
        permissions=permissions,
    )

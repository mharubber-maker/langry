from dataclasses import dataclass


@dataclass(slots=True)
class TenantMixin:
    brand_id: str | None = None
    branch_id: str | None = None

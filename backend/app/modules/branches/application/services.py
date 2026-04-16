from app.modules.branches.domain.entities import Branch


class BranchCatalogService:
    def blueprint(self) -> list[dict[str, str]]:
        return [
            {"code": "FACTORY", "purpose": "production and planning"},
            {"code": "WAREHOUSE", "purpose": "storage and transfers"},
            {"code": "SHOWROOM", "purpose": "sales and dispatch"},
        ]

    def validate(self, branch: Branch) -> None:
        if not branch.company_id:
            raise ValueError("company_id is required")
        if not branch.code:
            raise ValueError("code is required")
        if not branch.name:
            raise ValueError("name is required")

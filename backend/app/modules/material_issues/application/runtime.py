from app.core.exceptions import DomainError
from app.db.repositories.document_workflow import SQLAlchemyDocumentStatusHistoryRepository
from app.db.repositories.production import (
    SQLAlchemyMaterialIssueRepository,
    SQLAlchemyProductionOrderRepository,
)
from app.modules.material_issues.domain.entities import MaterialIssue, MaterialIssueItem
from app.modules.operational_support import (
    build_initial_status_change,
    build_status_change,
    generate_document_code,
)
from app.shared.enums.document_status import DocumentStatus
from app.shared.enums.production import ProductionOrderStatus


class MaterialIssueRuntimeService:
    def __init__(self, session) -> None:
        self.session = session
        self.repository = SQLAlchemyMaterialIssueRepository(session)
        self.production_orders = SQLAlchemyProductionOrderRepository(session)
        self.status_history = SQLAlchemyDocumentStatusHistoryRepository(session)

    def create(self, payload: dict):
        order = self.production_orders.get(payload["production_order_id"])
        if order is None:
            raise DomainError("Production order was not found.", code="production_order_not_found")
        if order.status not in {
            ProductionOrderStatus.RELEASED.value,
            ProductionOrderStatus.IN_PROGRESS.value,
        }:
            raise DomainError(
                "Material issues require a released production order.",
                code="invalid_production_order_state",
            )

        issue = MaterialIssue(
            production_order_id=payload["production_order_id"],
            warehouse_id=payload["warehouse_id"],
        )
        for item in payload["items"]:
            issue.add_item(MaterialIssueItem(**item))

        row = self.repository.add(issue, issue_no=generate_document_code("MI"))
        self.status_history.add(build_initial_status_change("MATERIAL_ISSUE", row.id))
        return row

    def list_all(self):
        return self.repository.list_all()

    def post(self, issue_id: str, actor_id: str | None = None):
        row = self.repository.get(issue_id)
        if row is None:
            raise DomainError("Material issue was not found.", code="material_issue_not_found")
        if row.status != DocumentStatus.DRAFT.value:
            raise DomainError("Only draft material issues can be posted.", code="invalid_material_issue_state")
        if not row.items:
            raise DomainError("Material issue cannot be posted without items.", code="empty_material_issue")

        self.repository.update_status(row, DocumentStatus.POSTED.value)
        self.status_history.add(
            build_status_change(
                "MATERIAL_ISSUE",
                row.id,
                current_status=DocumentStatus.DRAFT.value,
                target_status=DocumentStatus.POSTED,
                actor_id=actor_id,
            )
        )
        return row

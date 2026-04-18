from app.modules.document_workflow.application.services import DocumentWorkflowService
from app.modules.document_workflow.domain.entities import DocumentStatusChange
from app.shared.enums.document_status import DocumentStatus
from app.shared.utils import generate_uuid


def generate_document_code(prefix: str) -> str:
    return f"{prefix}-{generate_uuid().split('-')[0].upper()}"


def build_initial_status_change(document_type: str, document_id: str) -> DocumentStatusChange:
    service = DocumentWorkflowService()
    return service.change_status(
        document_type=document_type,
        document_id=document_id,
        current_status=None,
        target_status=DocumentStatus.DRAFT,
    )


def build_status_change(
    document_type: str,
    document_id: str,
    current_status: str,
    target_status: DocumentStatus,
    actor_id: str | None = None,
    reason: str | None = None,
) -> DocumentStatusChange:
    service = DocumentWorkflowService()
    return service.change_status(
        document_type=document_type,
        document_id=document_id,
        current_status=DocumentStatus(current_status),
        target_status=target_status,
        actor_id=actor_id,
        reason=reason,
    )

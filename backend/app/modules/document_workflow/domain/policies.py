from app.core.exceptions import DomainError
from app.shared.enums.document_status import ALLOWED_DOCUMENT_TRANSITIONS, DocumentStatus


class DocumentTransitionPolicy:
    @staticmethod
    def ensure_allowed(current: DocumentStatus | None, target: DocumentStatus) -> None:
        if current is None:
            if target != DocumentStatus.DRAFT:
                raise DomainError(
                    "New documents must start in DRAFT status.",
                    code="invalid_initial_status",
                )
            return

        allowed = ALLOWED_DOCUMENT_TRANSITIONS.get(current, set())
        if target not in allowed:
            raise DomainError(
                f"Transition from {current} to {target} is not allowed.",
                code="invalid_status_transition",
                details={"current": current, "target": target},
            )

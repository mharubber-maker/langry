from enum import StrEnum


class DocumentStatus(StrEnum):
    DRAFT = "DRAFT"
    PENDING_APPROVAL = "PENDING_APPROVAL"
    APPROVED = "APPROVED"
    POSTED = "POSTED"
    CANCELED = "CANCELED"
    REVERSED = "REVERSED"
    CLOSED = "CLOSED"


ALLOWED_DOCUMENT_TRANSITIONS: dict[DocumentStatus, set[DocumentStatus]] = {
    DocumentStatus.DRAFT: {
        DocumentStatus.PENDING_APPROVAL,
        DocumentStatus.APPROVED,
        DocumentStatus.POSTED,
        DocumentStatus.CANCELED,
    },
    DocumentStatus.PENDING_APPROVAL: {
        DocumentStatus.APPROVED,
        DocumentStatus.CANCELED,
        DocumentStatus.DRAFT,
    },
    DocumentStatus.APPROVED: {
        DocumentStatus.POSTED,
        DocumentStatus.CANCELED,
    },
    DocumentStatus.POSTED: {
        DocumentStatus.REVERSED,
        DocumentStatus.CLOSED,
    },
    DocumentStatus.REVERSED: set(),
    DocumentStatus.CANCELED: set(),
    DocumentStatus.CLOSED: set(),
}

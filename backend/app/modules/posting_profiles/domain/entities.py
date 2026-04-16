from dataclasses import dataclass

from app.core.exceptions import DomainError


@dataclass(frozen=True, slots=True)
class DocumentAccountingProfile:
    document_type: str
    event_code: str
    debit_account_id: str
    credit_account_id: str
    posting_key: str
    cost_center_id: str | None = None
    is_active: bool = True

    def validate(self) -> None:
        if self.debit_account_id == self.credit_account_id:
            raise DomainError(
                "Debit and credit accounts must be different in posting profile.",
                code="invalid_posting_profile",
            )
        if not self.posting_key.strip():
            raise DomainError("Posting key is required.", code="invalid_posting_profile")

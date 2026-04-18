from app.core.exceptions import DomainError
from app.db.models.posting_profiles import DocumentAccountingProfileModel
from app.db.repositories.posting_profiles import SQLAlchemyPostingProfileRepository
from app.modules.posting_profiles.domain.entities import DocumentAccountingProfile
from app.shared.utils import generate_uuid


class PostingProfileRuntimeService:
    def __init__(self, session) -> None:
        self.repository = SQLAlchemyPostingProfileRepository(session)

    def create(self, payload: dict) -> DocumentAccountingProfileModel:
        profile = DocumentAccountingProfile(**payload)
        profile.validate()

        row = DocumentAccountingProfileModel(
            id=generate_uuid(),
            document_type=profile.document_type,
            event_code=profile.event_code,
            debit_account_id=profile.debit_account_id,
            credit_account_id=profile.credit_account_id,
            cost_center_id=profile.cost_center_id,
            posting_key=profile.posting_key,
            is_active=profile.is_active,
        )
        self.repository.add(row)
        return row

    def list_active(self) -> list[DocumentAccountingProfileModel]:
        return self.repository.list_active()

    def resolve(self, document_type: str, event_code: str) -> DocumentAccountingProfileModel:
        row = self.repository.resolve(document_type=document_type, event_code=event_code)
        if row is None:
            raise DomainError(
                "No active posting profile was found for the requested document event.",
                code="posting_profile_not_found",
                details={"document_type": document_type, "event_code": event_code},
            )
        return row

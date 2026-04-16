from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models.posting_profiles import DocumentAccountingProfileModel


class SQLAlchemyPostingProfileRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, profile: DocumentAccountingProfileModel) -> DocumentAccountingProfileModel:
        self.session.add(profile)
        return profile

    def list_active(self) -> list[DocumentAccountingProfileModel]:
        stmt = (
            select(DocumentAccountingProfileModel)
            .where(DocumentAccountingProfileModel.is_active.is_(True))
            .order_by(
                DocumentAccountingProfileModel.document_type,
                DocumentAccountingProfileModel.event_code,
                DocumentAccountingProfileModel.posting_key,
            )
        )
        return list(self.session.execute(stmt).scalars().all())

    def resolve(self, document_type: str, event_code: str) -> DocumentAccountingProfileModel | None:
        stmt = (
            select(DocumentAccountingProfileModel)
            .where(DocumentAccountingProfileModel.document_type == document_type)
            .where(DocumentAccountingProfileModel.event_code == event_code)
            .where(DocumentAccountingProfileModel.is_active.is_(True))
            .order_by(DocumentAccountingProfileModel.posting_key)
        )
        return self.session.execute(stmt).scalar_one_or_none()

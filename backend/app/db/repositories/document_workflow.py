from datetime import UTC, datetime
from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models.document_workflow import (
    DocumentNumberSeriesModel,
    DocumentStatusHistoryModel,
)
from app.modules.document_workflow.domain.entities import (
    DocumentNumberSeries,
    DocumentStatusChange,
)


class SQLAlchemyDocumentNumberSeriesRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_active(
        self,
        document_type: str,
        series_code: str,
        branch_id: str | None = None,
        brand_id: str | None = None,
    ) -> DocumentNumberSeriesModel | None:
        stmt = (
            select(DocumentNumberSeriesModel)
            .where(DocumentNumberSeriesModel.document_type == document_type)
            .where(DocumentNumberSeriesModel.series_code == series_code)
            .where(DocumentNumberSeriesModel.branch_id == branch_id)
            .where(DocumentNumberSeriesModel.brand_id == brand_id)
            .where(DocumentNumberSeriesModel.is_active.is_(True))
        )
        return self.session.execute(stmt).scalar_one_or_none()

    def add(self, series: DocumentNumberSeries, branch_id: str | None = None) -> DocumentNumberSeriesModel:
        row = DocumentNumberSeriesModel(
            id=str(uuid4()),
            branch_id=branch_id,
            document_type=series.document_type,
            series_code=series.series_code,
            prefix=series.prefix,
            suffix=series.suffix,
            padding_length=series.padding_length,
            next_number=series.next_number,
        )
        self.session.add(row)
        return row


class SQLAlchemyDocumentStatusHistoryRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, change: DocumentStatusChange) -> DocumentStatusHistoryModel:
        row = DocumentStatusHistoryModel(
            id=str(uuid4()),
            document_type=change.document_type,
            document_id=change.document_id,
            old_status=change.old_status.value if change.old_status else None,
            new_status=change.new_status.value,
            change_reason=change.reason,
            changed_at=datetime.now(UTC),
            changed_by=change.changed_by,
        )
        self.session.add(row)
        return row

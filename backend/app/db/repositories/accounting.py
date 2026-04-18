from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db.models.accounting import AccountModel, JournalEntryLineModel, JournalEntryModel
from app.modules.accounting.domain.entities import JournalEntry
from app.shared.utils import generate_uuid


class SQLAlchemyJournalEntryRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(
        self,
        entry: JournalEntry,
        source_type: str,
        source_id: str,
        account_id_by_code: dict[str, str],
        entry_date: datetime | None = None,
    ) -> JournalEntryModel:
        row = JournalEntryModel(
            id=generate_uuid(),
            entry_no=entry.reference,
            source_type=source_type,
            source_id=source_id,
            status=entry.status.value,
            entry_date=entry_date or datetime.now(UTC),
        )
        self.session.add(row)
        self.session.flush()

        for line in entry.lines:
            account_id = account_id_by_code.get(line.account_code)
            if account_id is None:
                raise ValueError(f"Missing account id mapping for code {line.account_code}")
            self.session.add(
                JournalEntryLineModel(
                    id=generate_uuid(),
                    journal_entry_id=row.id,
                    account_id=account_id,
                    debit=line.debit,
                    credit=line.credit,
                )
            )

        return row

    def get(self, entry_id: str) -> JournalEntryModel | None:
        stmt = (
            select(JournalEntryModel)
            .options(selectinload(JournalEntryModel.lines))
            .where(JournalEntryModel.id == entry_id)
        )
        return self.session.execute(stmt).scalar_one_or_none()


class SQLAlchemyAccountRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get_codes_by_ids(self, account_ids: list[str]) -> dict[str, str]:
        stmt = select(AccountModel).where(AccountModel.id.in_(account_ids))
        rows = self.session.execute(stmt).scalars().all()
        return {row.id: row.account_code for row in rows}

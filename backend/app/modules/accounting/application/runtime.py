from app.core.exceptions import DomainError
from app.db.repositories.accounting import SQLAlchemyAccountRepository, SQLAlchemyJournalEntryRepository
from app.db.repositories.posting_profiles import SQLAlchemyPostingProfileRepository
from app.modules.accounting.application.posting_engine import AccountingPostingEngine


class AccountingPostingRuntimeService:
    def __init__(self, session) -> None:
        self.session = session
        self.engine = AccountingPostingEngine()
        self.profile_repository = SQLAlchemyPostingProfileRepository(session)
        self.account_repository = SQLAlchemyAccountRepository(session)
        self.journal_repository = SQLAlchemyJournalEntryRepository(session)

    def post_document(
        self,
        *,
        document_type: str,
        event_code: str,
        source_id: str,
        reference: str,
        amount: float,
    ):
        profile = self.profile_repository.resolve(document_type=document_type, event_code=event_code)
        if profile is None:
            raise DomainError(
                f"No posting profile found for {document_type}:{event_code}",
                code="posting_profile_not_found",
            )

        codes_by_id = self.account_repository.get_codes_by_ids(
            [profile.debit_account_id, profile.credit_account_id]
        )
        debit_code = codes_by_id.get(profile.debit_account_id)
        credit_code = codes_by_id.get(profile.credit_account_id)
        if debit_code is None or credit_code is None:
            raise DomainError(
                "Posting profile references accounts that are not available.",
                code="posting_account_not_found",
                details={
                    "document_type": document_type,
                    "event_code": event_code,
                    "debit_account_id": profile.debit_account_id,
                    "credit_account_id": profile.credit_account_id,
                },
            )
        prepared = self.engine.prepare_posted_entry(
            reference=reference,
            amount=amount,
            debit_account_id=profile.debit_account_id,
            credit_account_id=profile.credit_account_id,
            debit_account_code=debit_code,
            credit_account_code=credit_code,
        )
        return self.journal_repository.add(
            prepared.entry,
            source_type=document_type,
            source_id=source_id,
            account_id_by_code=prepared.account_id_by_code,
        )

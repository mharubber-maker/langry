from dataclasses import dataclass

from app.modules.accounting.domain.entities import JournalEntry, JournalEntryLine


@dataclass(frozen=True, slots=True)
class PostingPreparation:
    entry: JournalEntry
    account_id_by_code: dict[str, str]
    amount: float


class AccountingPostingEngine:
    def prepare_posted_entry(
        self,
        *,
        reference: str,
        amount: float,
        debit_account_id: str,
        credit_account_id: str,
        debit_account_code: str,
        credit_account_code: str,
    ) -> PostingPreparation:
        entry = JournalEntry(reference=reference)
        entry.add_line(JournalEntryLine(account_code=debit_account_code, debit=amount))
        entry.add_line(JournalEntryLine(account_code=credit_account_code, credit=amount))
        entry.post()
        return PostingPreparation(
            entry=entry,
            account_id_by_code={
                debit_account_code: debit_account_id,
                credit_account_code: credit_account_id,
            },
            amount=amount,
        )

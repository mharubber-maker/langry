from dataclasses import dataclass, field

from app.core.exceptions import DomainError
from app.shared.enums.accounting import JournalEntryStatus


@dataclass(frozen=True, slots=True)
class JournalEntryLine:
    account_code: str
    debit: float = 0.0
    credit: float = 0.0

    def __post_init__(self) -> None:
        if self.debit < 0 or self.credit < 0:
            raise DomainError("Debit and credit must be non-negative.", code="negative_amount")
        if self.debit and self.credit:
            raise DomainError("Line cannot contain debit and credit together.", code="mixed_line")
        if not self.debit and not self.credit:
            raise DomainError("Line must contain a debit or credit amount.", code="empty_line")


@dataclass(slots=True)
class JournalEntry:
    reference: str
    lines: list[JournalEntryLine] = field(default_factory=list)
    status: JournalEntryStatus = JournalEntryStatus.DRAFT

    def add_line(self, line: JournalEntryLine) -> None:
        if self.status != JournalEntryStatus.DRAFT:
            raise DomainError("Posted entries cannot be edited.", code="locked_journal_entry")
        self.lines.append(line)

    def is_balanced(self) -> bool:
        debit_total = sum(line.debit for line in self.lines)
        credit_total = sum(line.credit for line in self.lines)
        return round(debit_total, 2) == round(credit_total, 2) and debit_total > 0

    def post(self) -> None:
        if not self.lines:
            raise DomainError("Journal entry cannot be posted without lines.", code="empty_journal_entry")
        if not self.is_balanced():
            raise DomainError("Journal entry must be balanced before posting.", code="unbalanced_entry")
        self.status = JournalEntryStatus.POSTED

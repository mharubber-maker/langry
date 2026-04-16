from enum import StrEnum


class AccountNormalBalance(StrEnum):
    DEBIT = "DEBIT"
    CREDIT = "CREDIT"


class JournalEntryStatus(StrEnum):
    DRAFT = "DRAFT"
    POSTED = "POSTED"
    REVERSED = "REVERSED"
    CANCELED = "CANCELED"

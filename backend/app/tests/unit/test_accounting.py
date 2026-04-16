import unittest

from app.modules.accounting.domain.entities import JournalEntry, JournalEntryLine
from app.shared.enums.accounting import JournalEntryStatus


class AccountingTests(unittest.TestCase):
    def test_balanced_entry_can_post(self) -> None:
        entry = JournalEntry(reference="JV-1")
        entry.add_line(JournalEntryLine(account_code="113001", debit=100))
        entry.add_line(JournalEntryLine(account_code="211001", credit=100))

        entry.post()

        self.assertEqual(entry.status, JournalEntryStatus.POSTED)

    def test_unbalanced_entry_fails(self) -> None:
        entry = JournalEntry(reference="JV-2")
        entry.add_line(JournalEntryLine(account_code="113001", debit=100))
        entry.add_line(JournalEntryLine(account_code="211001", credit=90))

        with self.assertRaises(Exception):
            entry.post()


if __name__ == "__main__":
    unittest.main()

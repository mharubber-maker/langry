import unittest

from app.modules.accounting.application.posting_engine import AccountingPostingEngine
from app.modules.operational_support import (
    build_initial_status_change,
    build_status_change,
    generate_document_code,
)
from app.shared.enums.document_status import DocumentStatus


class PostingEngineAndSupportTests(unittest.TestCase):
    def test_generate_document_code_uses_prefix(self) -> None:
        code = generate_document_code("PO")
        self.assertTrue(code.startswith("PO-"))
        self.assertGreater(len(code), 4)

    def test_initial_status_change_starts_at_draft(self) -> None:
        change = build_initial_status_change("PURCHASE_ORDER", "1")
        self.assertIsNone(change.old_status)
        self.assertEqual(change.new_status, DocumentStatus.DRAFT)

    def test_status_change_builds_valid_transition(self) -> None:
        change = build_status_change(
            "PURCHASE_ORDER",
            "1",
            current_status=DocumentStatus.DRAFT.value,
            target_status=DocumentStatus.APPROVED,
        )
        self.assertEqual(change.old_status, DocumentStatus.DRAFT)
        self.assertEqual(change.new_status, DocumentStatus.APPROVED)

    def test_posting_engine_builds_balanced_entry(self) -> None:
        engine = AccountingPostingEngine()
        prepared = engine.prepare_posted_entry(
            reference="JE-1",
            amount=250,
            debit_account_id="A-1",
            credit_account_id="A-2",
            debit_account_code="113001",
            credit_account_code="211001",
        )
        self.assertEqual(prepared.amount, 250)
        self.assertEqual(prepared.entry.reference, "JE-1")
        self.assertEqual(len(prepared.entry.lines), 2)
        self.assertEqual(prepared.account_id_by_code["113001"], "A-1")
        self.assertEqual(prepared.account_id_by_code["211001"], "A-2")


if __name__ == "__main__":
    unittest.main()

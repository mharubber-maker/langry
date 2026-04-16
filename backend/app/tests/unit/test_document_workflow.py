import unittest

from app.modules.document_workflow.application.services import DocumentWorkflowService
from app.modules.document_workflow.domain.entities import DocumentNumberSeries
from app.shared.enums.document_status import DocumentStatus


class DocumentWorkflowTests(unittest.TestCase):
    def test_series_reserves_incremental_number(self) -> None:
        series = DocumentNumberSeries(
            document_type="SALES_ORDER",
            series_code="SO-2026",
            prefix="SO-",
            padding_length=4,
        )

        first_number = series.reserve_number()
        second_number = series.reserve_number()

        self.assertEqual(first_number, "SO-0001")
        self.assertEqual(second_number, "SO-0002")

    def test_invalid_transition_is_rejected(self) -> None:
        service = DocumentWorkflowService()

        with self.assertRaises(Exception):
            service.change_status(
                document_type="SALES_ORDER",
                document_id="1",
                current_status=DocumentStatus.DRAFT,
                target_status=DocumentStatus.REVERSED,
            )


if __name__ == "__main__":
    unittest.main()

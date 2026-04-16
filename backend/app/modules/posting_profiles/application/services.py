class PostingProfileBlueprintService:
    def examples(self) -> list[dict[str, str]]:
        return [
            {
                "document_type": "PURCHASE_RECEIPT",
                "event_code": "STOCK_IN",
                "meaning": "debit inventory, credit goods received not invoiced or payables",
            },
            {
                "document_type": "SALES_INVOICE",
                "event_code": "AR_REVENUE",
                "meaning": "debit receivables, credit revenue",
            },
            {
                "document_type": "PRODUCTION_RECEIPT",
                "event_code": "WIP_TO_FG",
                "meaning": "debit finished goods, credit work in progress",
            },
        ]

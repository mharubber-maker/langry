class PurchaseReceiptWorkflowService:
    def checklist(self) -> list[str]:
        return [
            "load approved purchase order",
            "capture actual received quantities",
            "target warehouse for stock increase",
            "post inventory and accounting effects",
        ]

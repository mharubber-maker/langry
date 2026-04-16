class ProductionOrderWorkflowService:
    def checklist(self) -> list[str]:
        return [
            "release order with target quantity",
            "issue raw materials",
            "record progress and receipts",
            "complete and settle production cost",
        ]

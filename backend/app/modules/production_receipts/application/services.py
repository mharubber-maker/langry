class ProductionReceiptWorkflowService:
    def checklist(self) -> list[str]:
        return [
            "capture good output quantities",
            "route output to finished-goods warehouse",
            "trigger QC when required",
            "post stock-in and WIP settlement",
        ]

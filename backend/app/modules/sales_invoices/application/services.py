class SalesInvoiceWorkflowService:
    def checklist(self) -> list[str]:
        return [
            "load approved order or direct sale context",
            "validate invoiced quantities",
            "post revenue and receivable",
            "close commercial cycle when fulfilled",
        ]

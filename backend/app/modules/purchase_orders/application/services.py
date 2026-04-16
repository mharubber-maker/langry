class PurchaseOrderWorkflowService:
    def checklist(self) -> list[dict[str, str]]:
        return [
            {"step": "draft", "goal": "capture supplier and lines"},
            {"step": "approval", "goal": "lock commercial commitment"},
            {"step": "receipt", "goal": "receive stock against order"},
            {"step": "posting", "goal": "generate accounting impact"},
        ]

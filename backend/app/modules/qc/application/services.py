class QcWorkflowService:
    def checklist(self) -> list[str]:
        return [
            "inspect produced quantity",
            "split accepted and rejected output",
            "route rejects to waste or rework decision",
            "release accepted stock for availability",
        ]

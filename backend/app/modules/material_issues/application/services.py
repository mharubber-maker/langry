class MaterialIssueWorkflowService:
    def checklist(self) -> list[str]:
        return [
            "load released production order",
            "issue approved raw materials",
            "post stock-out movement",
            "send cost impact to production cost layer",
        ]

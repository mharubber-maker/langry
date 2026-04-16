class BillOfMaterialWorkflowService:
    def checklist(self) -> list[str]:
        return [
            "define finished product output basis",
            "attach raw and accessory components",
            "capture expected scrap factor",
            "activate BOM version for planning and production",
        ]

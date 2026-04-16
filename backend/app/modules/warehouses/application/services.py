class WarehouseBlueprintService:
    def blueprint(self) -> list[dict[str, str]]:
        return [
            {"code": "RAW", "purpose": "raw materials"},
            {"code": "WIP", "purpose": "work in progress"},
            {"code": "FG", "purpose": "finished goods"},
            {"code": "RET", "purpose": "returns and quarantine"},
        ]

class CostingBlueprintService:
    def cost_elements(self) -> list[dict[str, str]]:
        return [
            {"code": "MATERIAL", "meaning": "actual raw and accessory consumption"},
            {"code": "LABOR", "meaning": "direct labor allocation"},
            {"code": "OVERHEAD", "meaning": "indirect manufacturing burden"},
            {"code": "WASTE", "meaning": "scrap and rejection impact"},
        ]

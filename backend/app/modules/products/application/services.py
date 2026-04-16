class ProductBlueprintService:
    def types(self) -> list[dict[str, str]]:
        return [
            {"code": "RAW_MATERIAL", "purpose": "fabric, accessories, packing inputs"},
            {"code": "SEMI_FINISHED", "purpose": "intermediate production output"},
            {"code": "FINISHED_GOOD", "purpose": "saleable lingerie SKU"},
            {"code": "SERVICE", "purpose": "non-stock commercial item"},
        ]

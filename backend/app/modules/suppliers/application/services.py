class SupplierPolicyService:
    def onboarding_checklist(self) -> list[str]:
        return [
            "assign unique supplier code",
            "capture payment and tax metadata in next phase",
            "verify contact channels",
            "activate supplier before purchase order usage",
        ]

class CustomerPolicyService:
    def onboarding_checklist(self) -> list[str]:
        return [
            "assign unique customer code",
            "validate contact details",
            "set credit policy in later phase",
            "activate customer before sales order usage",
        ]

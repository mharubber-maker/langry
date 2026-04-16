class AccountingPostingService:
    def posting_sequence(self) -> list[str]:
        return [
            "validate source document status",
            "build posting profile",
            "create balanced journal entry",
            "persist posting audit trail",
            "mark source as posted",
        ]

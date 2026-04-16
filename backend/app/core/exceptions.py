class DomainError(Exception):
    def __init__(self, message: str, code: str = "domain_error", details: dict | None = None) -> None:
        super().__init__(message)
        self.code = code
        self.details = details or {}

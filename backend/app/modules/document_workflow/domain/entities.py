from dataclasses import dataclass

from app.shared.enums.document_status import DocumentStatus


@dataclass(slots=True)
class DocumentNumberSeries:
    document_type: str
    series_code: str
    prefix: str = ""
    suffix: str = ""
    padding_length: int = 6
    next_number: int = 1

    def reserve_number(self) -> str:
        if self.padding_length < 1:
            raise ValueError("padding_length must be positive")
        if self.next_number < 1:
            raise ValueError("next_number must be positive")

        formatted = f"{self.prefix}{str(self.next_number).zfill(self.padding_length)}{self.suffix}"
        self.next_number += 1
        return formatted


@dataclass(frozen=True, slots=True)
class DocumentStatusChange:
    document_type: str
    document_id: str
    old_status: DocumentStatus | None
    new_status: DocumentStatus
    changed_by: str | None = None
    reason: str | None = None

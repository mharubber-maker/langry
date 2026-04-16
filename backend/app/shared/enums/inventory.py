from enum import StrEnum


class InventoryDirection(StrEnum):
    INBOUND = "IN"
    OUTBOUND = "OUT"
    NONE = "NONE"


class StockTransferStatus(StrEnum):
    DRAFT = "DRAFT"
    APPROVED = "APPROVED"
    POSTED = "POSTED"
    CANCELED = "CANCELED"

from dataclasses import dataclass


@dataclass(slots=True)
class VersionMixin:
    row_version: int = 1

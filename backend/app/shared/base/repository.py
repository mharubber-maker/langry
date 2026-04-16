from typing import Generic, Protocol, TypeVar

T = TypeVar("T")


class Repository(Protocol, Generic[T]):
    def add(self, entity: T) -> None:
        ...

    def get(self, entity_id: str) -> T | None:
        ...

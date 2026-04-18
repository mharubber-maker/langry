from app.db.repositories.common import SQLAlchemyModelRepository
from app.shared.utils import generate_uuid


class MasterDataRuntimeService:
    def __init__(self, session, model: type, order_by_field: str = "name") -> None:
        self.repository = SQLAlchemyModelRepository(session, model)
        self.model = model
        self.order_by_field = order_by_field

    def create(self, payload: dict) -> object:
        instance = self.model(id=generate_uuid(), **payload)
        self.repository.add(instance)
        return instance

    def list_all(self) -> list[object]:
        return list(self.repository.list_all(getattr(self.model, self.order_by_field)))


def serialize_model(instance: object, fields: list[str]) -> dict[str, object]:
    return {field_name: getattr(instance, field_name) for field_name in fields}

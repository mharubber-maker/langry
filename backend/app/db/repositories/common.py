from collections.abc import Sequence
from typing import Any

from sqlalchemy import Select, select
from sqlalchemy.orm import Session


class SQLAlchemyModelRepository:
    def __init__(self, session: Session, model: type) -> None:
        self.session = session
        self.model = model

    def add(self, instance: Any) -> Any:
        self.session.add(instance)
        return instance

    def list_all(self, *order_by: Any) -> Sequence[Any]:
        stmt: Select[Any] = select(self.model)
        if order_by:
            stmt = stmt.order_by(*order_by)
        return self.session.execute(stmt).scalars().all()

    def get_by_id(self, entity_id: str) -> Any | None:
        stmt = select(self.model).where(self.model.id == entity_id)
        return self.session.execute(stmt).scalar_one_or_none()

    def get_one_by(self, **filters: Any) -> Any | None:
        stmt: Select[Any] = select(self.model)
        for field_name, field_value in filters.items():
            stmt = stmt.where(getattr(self.model, field_name) == field_value)
        return self.session.execute(stmt).scalar_one_or_none()

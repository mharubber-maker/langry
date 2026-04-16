from dataclasses import dataclass

from app.core.exceptions import DomainError


@dataclass(slots=True)
class ProductCostSnapshot:
    quantity_basis: float
    material_cost: float = 0
    labor_cost: float = 0
    overhead_cost: float = 0
    waste_cost: float = 0
    total_cost: float = 0
    cost_per_unit: float = 0

    def finalize(self) -> None:
        if self.quantity_basis <= 0:
            raise DomainError("Quantity basis must be positive for costing.", code="invalid_qty")
        self.total_cost = self.material_cost + self.labor_cost + self.overhead_cost + self.waste_cost
        self.cost_per_unit = self.total_cost / self.quantity_basis


@dataclass(frozen=True, slots=True)
class CostPostingRule:
    code: str
    description: str

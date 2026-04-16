import unittest

from app.modules.customers.application.services import CustomerPolicyService
from app.modules.products.application.services import ProductBlueprintService
from app.modules.suppliers.application.services import SupplierPolicyService
from app.modules.warehouses.application.services import WarehouseBlueprintService


class MasterDataTests(unittest.TestCase):
    def test_product_types_include_finished_goods(self) -> None:
        codes = {row["code"] for row in ProductBlueprintService().types()}
        self.assertIn("FINISHED_GOOD", codes)

    def test_warehouse_blueprint_includes_finished_goods_zone(self) -> None:
        codes = {row["code"] for row in WarehouseBlueprintService().blueprint()}
        self.assertIn("FG", codes)

    def test_customer_onboarding_has_activation_step(self) -> None:
        checklist = CustomerPolicyService().onboarding_checklist()
        self.assertTrue(any("activate customer" in step for step in checklist))

    def test_supplier_onboarding_has_activation_step(self) -> None:
        checklist = SupplierPolicyService().onboarding_checklist()
        self.assertTrue(any("activate supplier" in step for step in checklist))


if __name__ == "__main__":
    unittest.main()

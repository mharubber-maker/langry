import unittest
from uuid import uuid4

try:
    from sqlalchemy import create_engine
    from sqlalchemy.orm import Session, sessionmaker

    from app.db import models  # noqa: F401
    from app.db.models.accounting import AccountModel, AccountTypeModel
    from app.db.models.base import Base
    from app.db.models.branches import BranchModel
    from app.db.models.customers import CustomerModel
    from app.db.models.products import ProductModel
    from app.db.models.suppliers import SupplierModel
    from app.db.models.warehouses import WarehouseModel
    from app.db.repositories.accounting import SQLAlchemyJournalEntryRepository
    from app.db.repositories.commercial import SQLAlchemyPurchaseOrderRepository
    from app.db.repositories.inventory import SQLAlchemyStockTransferRepository
    from app.db.repositories.production import (
        SQLAlchemyBillOfMaterialRepository,
        SQLAlchemyProductionOrderRepository,
        SQLAlchemyProductionRoutingRepository,
    )

    SQLALCHEMY_AVAILABLE = True
except ModuleNotFoundError:
    SQLALCHEMY_AVAILABLE = False

from app.modules.accounting.domain.entities import JournalEntry, JournalEntryLine
from app.modules.bills_of_materials.domain.entities import BillOfMaterial, BillOfMaterialItem
from app.modules.inventory.domain.entities import StockTransfer, StockTransferItem
from app.modules.production_orders.domain.entities import ProductionOrder
from app.modules.production_routings.domain.entities import ProductionRouting, ProductionRoutingStep
from app.modules.purchase_orders.domain.entities import PurchaseOrder, PurchaseOrderItem
from app.shared.enums.accounting import AccountNormalBalance


@unittest.skipUnless(SQLALCHEMY_AVAILABLE, "sqlalchemy is not installed in the local environment")
class RepositoryIntegrationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.engine = create_engine("sqlite+pysqlite:///:memory:", future=True)
        Base.metadata.create_all(self.engine)
        self.SessionLocal = sessionmaker(bind=self.engine, class_=Session, expire_on_commit=False)
        self.session = self.SessionLocal()
        self.seed_reference_data()

    def tearDown(self) -> None:
        self.session.close()
        Base.metadata.drop_all(self.engine)
        self.engine.dispose()

    def seed_reference_data(self) -> None:
        branch_id = str(uuid4())
        warehouse_id = str(uuid4())
        warehouse_2_id = str(uuid4())
        product_fg_id = str(uuid4())
        product_rm_id = str(uuid4())
        supplier_id = str(uuid4())
        customer_id = str(uuid4())
        account_type_id = str(uuid4())
        debit_account_id = str(uuid4())
        credit_account_id = str(uuid4())

        self.branch_id = branch_id
        self.warehouse_id = warehouse_id
        self.warehouse_2_id = warehouse_2_id
        self.product_fg_id = product_fg_id
        self.product_rm_id = product_rm_id
        self.supplier_id = supplier_id
        self.customer_id = customer_id
        self.debit_account_id = debit_account_id
        self.credit_account_id = credit_account_id

        self.session.add(
            BranchModel(id=branch_id, company_id=str(uuid4()), code="MAIN", name="Main Branch")
        )
        self.session.add(
            WarehouseModel(id=warehouse_id, branch_id=branch_id, code="FG", name="Finished Goods")
        )
        self.session.add(
            WarehouseModel(id=warehouse_2_id, branch_id=branch_id, code="RAW", name="Raw Materials")
        )
        self.session.add(
            ProductModel(id=product_fg_id, sku="FG-001", name="Bra Set", product_type="FINISHED_GOOD")
        )
        self.session.add(
            ProductModel(id=product_rm_id, sku="RM-001", name="Fabric Roll", product_type="RAW_MATERIAL")
        )
        self.session.add(SupplierModel(id=supplier_id, code="SUP-1", name="Main Supplier"))
        self.session.add(CustomerModel(id=customer_id, code="CUS-1", name="Main Customer"))
        self.session.add(
            AccountTypeModel(
                id=account_type_id,
                code="ASSET",
                name="Assets",
                normal_balance=AccountNormalBalance.DEBIT.value,
            )
        )
        self.session.add(
            AccountModel(
                id=debit_account_id,
                account_type_id=account_type_id,
                account_code="113001",
                account_name="Inventory",
            )
        )
        self.session.add(
            AccountModel(
                id=credit_account_id,
                account_type_id=account_type_id,
                account_code="211001",
                account_name="Payables",
            )
        )
        self.session.commit()

    def test_stock_transfer_repository_persists_items(self) -> None:
        repo = SQLAlchemyStockTransferRepository(self.session)
        transfer = StockTransfer(
            reference="TR-1",
            from_warehouse_id=self.warehouse_id,
            to_warehouse_id=self.warehouse_2_id,
        )
        transfer.add_item(StockTransferItem(product_id=self.product_fg_id, quantity=5))
        row = repo.add(transfer)
        self.session.commit()

        loaded = repo.get(row.id)
        self.assertIsNotNone(loaded)
        self.assertEqual(len(loaded.items), 1)

    def test_purchase_order_repository_persists_items(self) -> None:
        repo = SQLAlchemyPurchaseOrderRepository(self.session)
        order = PurchaseOrder(supplier_id=self.supplier_id)
        order.add_item(PurchaseOrderItem(product_id=self.product_rm_id, quantity=10, unit_cost=20))
        row = repo.add(order, order_no="PO-1")
        self.session.commit()

        loaded = repo.get(row.id)
        self.assertIsNotNone(loaded)
        self.assertEqual(len(loaded.items), 1)

    def test_production_definition_repositories_persist_bom_and_routing(self) -> None:
        bom_repo = SQLAlchemyBillOfMaterialRepository(self.session)
        routing_repo = SQLAlchemyProductionRoutingRepository(self.session)

        bom = BillOfMaterial(product_id=self.product_fg_id, code="BOM-1")
        bom.add_item(BillOfMaterialItem(component_product_id=self.product_rm_id, quantity=2))
        routing = ProductionRouting(product_id=self.product_fg_id, code="ROUT-1")
        routing.add_step(ProductionRoutingStep(sequence_no=1, step_code="CUT", step_name="Cutting"))

        bom_repo.add(bom)
        routing_repo.add(routing)
        self.session.commit()

        loaded_bom = bom_repo.get_active_for_product(self.product_fg_id)
        loaded_routing = routing_repo.get_active_for_product(self.product_fg_id)

        self.assertIsNotNone(loaded_bom)
        self.assertEqual(len(loaded_bom.items), 1)
        self.assertIsNotNone(loaded_routing)
        self.assertEqual(len(loaded_routing.steps), 1)

    def test_production_order_and_journal_entry_repositories_persist(self) -> None:
        production_repo = SQLAlchemyProductionOrderRepository(self.session)
        accounting_repo = SQLAlchemyJournalEntryRepository(self.session)

        order = ProductionOrder(product_id=self.product_fg_id, warehouse_id=self.warehouse_id, planned_quantity=10)
        order_row = production_repo.add(order, order_no="MO-1")

        entry = JournalEntry(reference="JV-1")
        entry.add_line(JournalEntryLine(account_code="113001", debit=100))
        entry.add_line(JournalEntryLine(account_code="211001", credit=100))
        entry.post()
        journal_row = accounting_repo.add(
            entry,
            source_type="PURCHASE_RECEIPT",
            source_id=str(uuid4()),
            account_id_by_code={
                "113001": self.debit_account_id,
                "211001": self.credit_account_id,
            },
        )
        self.session.commit()

        loaded_order = production_repo.get(order_row.id)
        loaded_journal = accounting_repo.get(journal_row.id)

        self.assertIsNotNone(loaded_order)
        self.assertIsNotNone(loaded_journal)
        self.assertEqual(len(loaded_journal.lines), 2)


if __name__ == "__main__":
    unittest.main()

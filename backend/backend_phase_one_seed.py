from __future__ import annotations

from collections.abc import Iterable
from datetime import UTC, datetime
from uuid import uuid4

from sqlalchemy import select

from app.core.database import SessionLocal
from app.db.models.accounting import AccountModel, AccountTypeModel
from app.db.models.branches import BranchModel
from app.db.models.inventory import InventoryTxnTypeModel
from app.db.models.posting_profiles import DocumentAccountingProfileModel
from app.db.models.products import ProductModel
from app.db.models.supplier_pricing import SupplierProductPriceModel
from app.db.models.suppliers import SupplierModel
from app.db.models.warehouses import WarehouseModel
from app.shared.enums.accounting import AccountNormalBalance
from app.shared.enums.inventory import InventoryDirection

ACCOUNT_TYPES = [
    ("ASSET", "Assets", AccountNormalBalance.DEBIT.value),
    ("LIABILITY", "Liabilities", AccountNormalBalance.CREDIT.value),
    ("EQUITY", "Equity", AccountNormalBalance.CREDIT.value),
    ("REVENUE", "Revenue", AccountNormalBalance.CREDIT.value),
    ("EXPENSE", "Expense", AccountNormalBalance.DEBIT.value),
    ("COGS", "Cost of Goods Sold", AccountNormalBalance.DEBIT.value),
]

INVENTORY_TXN_TYPES = [
    ("PURCHASE_RECEIPT", "Purchase Receipt", InventoryDirection.INBOUND.value, True, True),
    ("PURCHASE_RETURN", "Purchase Return", InventoryDirection.OUTBOUND.value, True, True),
    ("PRODUCTION_ISSUE", "Production Issue", InventoryDirection.OUTBOUND.value, True, True),
    ("PRODUCTION_RECEIPT", "Production Receipt", InventoryDirection.INBOUND.value, True, True),
    ("TRANSFER_OUT", "Transfer Out", InventoryDirection.OUTBOUND.value, True, True),
    ("TRANSFER_IN", "Transfer In", InventoryDirection.INBOUND.value, True, True),
    ("ADJUSTMENT_IN", "Adjustment In", InventoryDirection.INBOUND.value, True, True),
    ("ADJUSTMENT_OUT", "Adjustment Out", InventoryDirection.OUTBOUND.value, True, True),
]

DEMO_COMPANY_ID = "company-demo"
DEMO_BRANCH_ID = "branch-demo-hq"
DEMO_WAREHOUSE_ID = "warehouse-demo-main"
DEMO_PRODUCTS = [
    ("prod-fabric-lace", "FAB-LACE", "Lace Fabric", "RAW_MATERIAL"),
    ("prod-hook-set", "HOOK-SET", "Hook And Eye Set", "RAW_MATERIAL"),
]
DEMO_SUPPLIERS = [
    ("sup-alpha", "SUP-ALPHA", "Alpha Textiles"),
    ("sup-beta", "SUP-BETA", "Beta Trims"),
]
DEMO_SUPPLIER_PRICES = [
    ("sup-alpha", "prod-fabric-lace", 120.0, "EGP", 1.0, 5),
    ("sup-alpha", "prod-hook-set", 35.0, "EGP", 1.0, 5),
    ("sup-beta", "prod-fabric-lace", 118.0, "EGP", 1.0, 7),
    ("sup-beta", "prod-hook-set", 38.0, "EGP", 1.0, 2),
]
DEMO_ACCOUNTS = [
    ("ASSET", "1100", "Inventory Raw Materials"),
    ("LIABILITY", "2100", "Goods Received Not Invoiced"),
    ("ASSET", "1200", "Accounts Receivable"),
    ("REVENUE", "4100", "Sales Revenue"),
]


def get_or_create(session, model, filters: dict, defaults: dict):
    instance = session.execute(select(model).filter_by(**filters)).scalar_one_or_none()
    if instance is not None:
        return instance, False

    instance = model(**filters, **defaults)
    session.add(instance)
    session.flush()
    return instance, True


def seed_account_types(session) -> dict[str, AccountTypeModel]:
    rows: dict[str, AccountTypeModel] = {}
    for code, name, balance in ACCOUNT_TYPES:
        row, _ = get_or_create(
            session,
            AccountTypeModel,
            {"code": code},
            {
                "id": str(uuid4()),
                "name": name,
                "normal_balance": balance,
            },
        )
        rows[code] = row
    return rows


def seed_inventory_txn_types(session) -> None:
    for code, name, direction, affects_cost, is_system in INVENTORY_TXN_TYPES:
        get_or_create(
            session,
            InventoryTxnTypeModel,
            {"code": code},
            {
                "id": str(uuid4()),
                "name": name,
                "direction": direction,
                "affects_cost": affects_cost,
                "is_system": is_system,
            },
        )


def seed_demo_structure(session) -> tuple[BranchModel, WarehouseModel]:
    branch, _ = get_or_create(
        session,
        BranchModel,
        {"code": "HQ"},
        {
            "id": DEMO_BRANCH_ID,
            "company_id": DEMO_COMPANY_ID,
            "name": "Headquarters",
            "branch_type": "OPERATIONS",
            "is_active": True,
        },
    )
    warehouse, _ = get_or_create(
        session,
        WarehouseModel,
        {"code": "MAIN"},
        {
            "id": DEMO_WAREHOUSE_ID,
            "branch_id": branch.id,
            "name": "Main Warehouse",
            "warehouse_type": "STANDARD",
            "is_active": True,
        },
    )
    return branch, warehouse


def seed_demo_products(session) -> list[ProductModel]:
    rows: list[ProductModel] = []
    for product_id, sku, name, product_type in DEMO_PRODUCTS:
        row, _ = get_or_create(
            session,
            ProductModel,
            {"sku": sku},
            {
                "id": product_id,
                "name": name,
                "product_type": product_type,
                "default_uom": "EA",
                "is_active": True,
            },
        )
        rows.append(row)
    return rows


def seed_demo_suppliers(session) -> list[SupplierModel]:
    rows: list[SupplierModel] = []
    for supplier_id, code, name in DEMO_SUPPLIERS:
        row, _ = get_or_create(
            session,
            SupplierModel,
            {"code": code},
            {
                "id": supplier_id,
                "name": name,
                "is_active": True,
            },
        )
        rows.append(row)
    return rows


def seed_demo_supplier_prices(session) -> None:
    for supplier_id, product_id, unit_price, currency_code, minimum_order_qty, lead_time_days in DEMO_SUPPLIER_PRICES:
        existing = session.execute(
            select(SupplierProductPriceModel)
            .where(SupplierProductPriceModel.supplier_id == supplier_id)
            .where(SupplierProductPriceModel.product_id == product_id)
            .where(SupplierProductPriceModel.is_active.is_(True))
        ).scalar_one_or_none()
        if existing is None:
            session.add(
                SupplierProductPriceModel(
                    id=str(uuid4()),
                    supplier_id=supplier_id,
                    product_id=product_id,
                    unit_price=unit_price,
                    currency_code=currency_code,
                    minimum_order_qty=minimum_order_qty,
                    lead_time_days=lead_time_days,
                    is_active=True,
                )
            )


def seed_demo_accounts(session, account_types: dict[str, AccountTypeModel]) -> dict[str, AccountModel]:
    rows: dict[str, AccountModel] = {}
    for account_type_code, account_code, account_name in DEMO_ACCOUNTS:
        row, _ = get_or_create(
            session,
            AccountModel,
            {"account_code": account_code},
            {
                "id": str(uuid4()),
                "account_type_id": account_types[account_type_code].id,
                "account_name": account_name,
                "account_level": 1,
                "is_leaf": True,
                "allow_posting": True,
                "is_active": True,
            },
        )
        rows[account_code] = row
    return rows


def seed_posting_profiles(session, accounts: dict[str, AccountModel]) -> None:
    profiles = [
        ("PURCHASE_RECEIPT", "STOCK_IN", accounts["1100"].id, accounts["2100"].id, "purchase-receipt-stock"),
        ("SALES_INVOICE", "AR_REVENUE", accounts["1200"].id, accounts["4100"].id, "sales-ar-revenue"),
    ]
    for document_type, event_code, debit_account_id, credit_account_id, posting_key in profiles:
        existing = session.execute(
            select(DocumentAccountingProfileModel)
            .where(DocumentAccountingProfileModel.document_type == document_type)
            .where(DocumentAccountingProfileModel.event_code == event_code)
            .where(DocumentAccountingProfileModel.is_active.is_(True))
        ).scalar_one_or_none()
        if existing is None:
            session.add(
                DocumentAccountingProfileModel(
                    id=str(uuid4()),
                    document_type=document_type,
                    event_code=event_code,
                    debit_account_id=debit_account_id,
                    credit_account_id=credit_account_id,
                    posting_key=posting_key,
                    is_active=True,
                )
            )


def seed_database() -> dict[str, list[str]]:
    summary: dict[str, list[str]] = {
        "branches": [],
        "warehouses": [],
        "products": [],
        "suppliers": [],
        "supplier_prices": [],
        "accounts": [],
        "posting_profiles": [],
    }
    session = SessionLocal()
    try:
        account_types = seed_account_types(session)
        seed_inventory_txn_types(session)
        branch, warehouse = seed_demo_structure(session)
        products = seed_demo_products(session)
        suppliers = seed_demo_suppliers(session)
        seed_demo_supplier_prices(session)
        accounts = seed_demo_accounts(session, account_types)
        seed_posting_profiles(session, accounts)

        session.commit()
        summary["branches"].append(branch.code)
        summary["warehouses"].append(warehouse.code)
        summary["products"] = [product.sku for product in products]
        summary["suppliers"] = [supplier.code for supplier in suppliers]
        summary["supplier_prices"] = [f"{supplier_id}:{product_id}" for supplier_id, product_id, *_ in DEMO_SUPPLIER_PRICES]
        summary["accounts"] = list(accounts)
        summary["posting_profiles"] = ["PURCHASE_RECEIPT:STOCK_IN", "SALES_INVOICE:AR_REVENUE"]
        return summary
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def print_summary(summary: dict[str, list[str]]) -> None:
    print("Seed completed:")
    for key, values in summary.items():
        print(f"- {key}: {', '.join(values)}")


if __name__ == "__main__":
    print_summary(seed_database())

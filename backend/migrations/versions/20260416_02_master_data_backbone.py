"""master data backbone

Revision ID: 20260416_02
Revises: 20260416_01
Create Date: 2026-04-16
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260416_02"
down_revision: str | None = "20260416_01"
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "warehouses",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("branch_id", sa.String(length=36), sa.ForeignKey("branches.id"), nullable=False),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("warehouse_type", sa.String(length=30), nullable=False, server_default="STANDARD"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("created_by", sa.String(length=36), nullable=True),
        sa.Column("updated_by", sa.String(length=36), nullable=True),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("deleted_by", sa.String(length=36), nullable=True),
        sa.Column("delete_reason", sa.Text(), nullable=True),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("branch_id", "code", name="uq_warehouses_branch_code"),
    )
    op.create_index("ix_warehouses_branch_active", "warehouses", ["branch_id", "is_active"])

    op.create_table(
        "products",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("sku", sa.String(length=50), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("product_type", sa.String(length=30), nullable=False, server_default="FINISHED_GOOD"),
        sa.Column("default_uom", sa.String(length=20), nullable=False, server_default="EA"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("created_by", sa.String(length=36), nullable=True),
        sa.Column("updated_by", sa.String(length=36), nullable=True),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("deleted_by", sa.String(length=36), nullable=True),
        sa.Column("delete_reason", sa.Text(), nullable=True),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("sku", name="uq_products_sku"),
    )
    op.create_index("ix_products_type_active", "products", ["product_type", "is_active"])

    op.create_table(
        "customers",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("phone", sa.String(length=30), nullable=True),
        sa.Column("email", sa.String(length=100), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("created_by", sa.String(length=36), nullable=True),
        sa.Column("updated_by", sa.String(length=36), nullable=True),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("deleted_by", sa.String(length=36), nullable=True),
        sa.Column("delete_reason", sa.Text(), nullable=True),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("code", name="uq_customers_code"),
    )
    op.create_index("ix_customers_active", "customers", ["is_active"])

    op.create_table(
        "suppliers",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("phone", sa.String(length=30), nullable=True),
        sa.Column("email", sa.String(length=100), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("created_by", sa.String(length=36), nullable=True),
        sa.Column("updated_by", sa.String(length=36), nullable=True),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("deleted_by", sa.String(length=36), nullable=True),
        sa.Column("delete_reason", sa.Text(), nullable=True),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("code", name="uq_suppliers_code"),
    )
    op.create_index("ix_suppliers_active", "suppliers", ["is_active"])

    op.create_foreign_key(
        "fk_stock_transfers_from_warehouse_id_warehouses",
        "stock_transfers",
        "warehouses",
        ["from_warehouse_id"],
        ["id"],
    )
    op.create_foreign_key(
        "fk_stock_transfers_to_warehouse_id_warehouses",
        "stock_transfers",
        "warehouses",
        ["to_warehouse_id"],
        ["id"],
    )
    op.create_foreign_key(
        "fk_stock_transfer_items_product_id_products",
        "stock_transfer_items",
        "products",
        ["product_id"],
        ["id"],
    )
    op.create_foreign_key(
        "fk_stock_counts_warehouse_id_warehouses",
        "stock_counts",
        "warehouses",
        ["warehouse_id"],
        ["id"],
    )
    op.create_foreign_key(
        "fk_stock_count_items_product_id_products",
        "stock_count_items",
        "products",
        ["product_id"],
        ["id"],
    )
    op.create_foreign_key(
        "fk_inventory_adjustments_warehouse_id_warehouses",
        "inventory_adjustments",
        "warehouses",
        ["warehouse_id"],
        ["id"],
    )
    op.create_foreign_key(
        "fk_inventory_adjustment_items_product_id_products",
        "inventory_adjustment_items",
        "products",
        ["product_id"],
        ["id"],
    )
    op.create_foreign_key(
        "fk_purchase_request_items_product_id_products",
        "purchase_request_items",
        "products",
        ["product_id"],
        ["id"],
    )
    op.create_foreign_key(
        "fk_sales_orders_customer_id_customers",
        "sales_orders",
        "customers",
        ["customer_id"],
        ["id"],
    )
    op.create_foreign_key(
        "fk_sales_order_items_product_id_products",
        "sales_order_items",
        "products",
        ["product_id"],
        ["id"],
    )


def downgrade() -> None:
    op.drop_constraint("fk_sales_order_items_product_id_products", "sales_order_items", type_="foreignkey")
    op.drop_constraint("fk_sales_orders_customer_id_customers", "sales_orders", type_="foreignkey")
    op.drop_constraint(
        "fk_purchase_request_items_product_id_products",
        "purchase_request_items",
        type_="foreignkey",
    )
    op.drop_constraint(
        "fk_inventory_adjustment_items_product_id_products",
        "inventory_adjustment_items",
        type_="foreignkey",
    )
    op.drop_constraint(
        "fk_inventory_adjustments_warehouse_id_warehouses",
        "inventory_adjustments",
        type_="foreignkey",
    )
    op.drop_constraint("fk_stock_count_items_product_id_products", "stock_count_items", type_="foreignkey")
    op.drop_constraint("fk_stock_counts_warehouse_id_warehouses", "stock_counts", type_="foreignkey")
    op.drop_constraint("fk_stock_transfer_items_product_id_products", "stock_transfer_items", type_="foreignkey")
    op.drop_constraint(
        "fk_stock_transfers_to_warehouse_id_warehouses",
        "stock_transfers",
        type_="foreignkey",
    )
    op.drop_constraint(
        "fk_stock_transfers_from_warehouse_id_warehouses",
        "stock_transfers",
        type_="foreignkey",
    )
    op.drop_index("ix_suppliers_active", table_name="suppliers")
    op.drop_table("suppliers")
    op.drop_index("ix_customers_active", table_name="customers")
    op.drop_table("customers")
    op.drop_index("ix_products_type_active", table_name="products")
    op.drop_table("products")
    op.drop_index("ix_warehouses_branch_active", table_name="warehouses")
    op.drop_table("warehouses")

"""commercial documents and posting profiles

Revision ID: 20260416_03
Revises: 20260416_02
Create Date: 2026-04-16
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260416_03"
down_revision: str | None = "20260416_02"
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "purchase_orders",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("branch_id", sa.String(length=36), sa.ForeignKey("branches.id"), nullable=True),
        sa.Column("purchase_request_id", sa.String(length=36), sa.ForeignKey("purchase_requests.id"), nullable=True),
        sa.Column("supplier_id", sa.String(length=36), sa.ForeignKey("suppliers.id"), nullable=False),
        sa.Column("order_no", sa.String(length=50), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("order_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("expected_date", sa.DateTime(timezone=True), nullable=True),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("order_no", name="uq_purchase_orders_order_no"),
    )
    op.create_index("ix_purchase_orders_branch_status", "purchase_orders", ["branch_id", "status"])

    op.create_table(
        "purchase_order_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("purchase_order_id", sa.String(length=36), sa.ForeignKey("purchase_orders.id"), nullable=False),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("quantity", sa.Float(), nullable=False),
        sa.Column("unit_cost", sa.Float(), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("quantity > 0", name="ck_purchase_order_items_qty_positive"),
        sa.CheckConstraint("unit_cost >= 0", name="ck_purchase_order_items_cost_non_negative"),
    )

    op.create_table(
        "purchase_receipts",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("branch_id", sa.String(length=36), sa.ForeignKey("branches.id"), nullable=True),
        sa.Column("purchase_order_id", sa.String(length=36), sa.ForeignKey("purchase_orders.id"), nullable=False),
        sa.Column("warehouse_id", sa.String(length=36), sa.ForeignKey("warehouses.id"), nullable=False),
        sa.Column("supplier_id", sa.String(length=36), sa.ForeignKey("suppliers.id"), nullable=False),
        sa.Column("receipt_no", sa.String(length=50), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("receipt_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("receipt_no", name="uq_purchase_receipts_receipt_no"),
    )
    op.create_index("ix_purchase_receipts_branch_status", "purchase_receipts", ["branch_id", "status"])

    op.create_table(
        "purchase_receipt_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("purchase_receipt_id", sa.String(length=36), sa.ForeignKey("purchase_receipts.id"), nullable=False),
        sa.Column(
            "purchase_order_item_id",
            sa.String(length=36),
            sa.ForeignKey("purchase_order_items.id"),
            nullable=True,
        ),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("quantity_received", sa.Float(), nullable=False),
        sa.Column("unit_cost", sa.Float(), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("quantity_received > 0", name="ck_purchase_receipt_items_qty_positive"),
        sa.CheckConstraint("unit_cost >= 0", name="ck_purchase_receipt_items_cost_non_negative"),
    )

    op.create_table(
        "sales_invoices",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("branch_id", sa.String(length=36), sa.ForeignKey("branches.id"), nullable=True),
        sa.Column("sales_order_id", sa.String(length=36), sa.ForeignKey("sales_orders.id"), nullable=True),
        sa.Column("customer_id", sa.String(length=36), sa.ForeignKey("customers.id"), nullable=False),
        sa.Column("invoice_no", sa.String(length=50), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("invoice_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("due_date", sa.DateTime(timezone=True), nullable=True),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("invoice_no", name="uq_sales_invoices_invoice_no"),
    )
    op.create_index("ix_sales_invoices_branch_status", "sales_invoices", ["branch_id", "status"])

    op.create_table(
        "sales_invoice_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("sales_invoice_id", sa.String(length=36), sa.ForeignKey("sales_invoices.id"), nullable=False),
        sa.Column("sales_order_item_id", sa.String(length=36), sa.ForeignKey("sales_order_items.id"), nullable=True),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("quantity", sa.Float(), nullable=False),
        sa.Column("unit_price", sa.Float(), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("quantity > 0", name="ck_sales_invoice_items_qty_positive"),
        sa.CheckConstraint("unit_price >= 0", name="ck_sales_invoice_items_price_non_negative"),
    )

    op.create_table(
        "document_accounting_profiles",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("document_type", sa.String(length=50), nullable=False),
        sa.Column("event_code", sa.String(length=50), nullable=False),
        sa.Column("debit_account_id", sa.String(length=36), sa.ForeignKey("accounts.id"), nullable=False),
        sa.Column("credit_account_id", sa.String(length=36), sa.ForeignKey("accounts.id"), nullable=False),
        sa.Column("cost_center_id", sa.String(length=36), nullable=True),
        sa.Column("posting_key", sa.String(length=100), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint(
            "document_type",
            "event_code",
            "posting_key",
            name="uq_document_accounting_profiles_key",
        ),
    )
    op.create_index(
        "ix_document_accounting_profiles_lookup",
        "document_accounting_profiles",
        ["document_type", "event_code", "is_active"],
    )


def downgrade() -> None:
    op.drop_index("ix_document_accounting_profiles_lookup", table_name="document_accounting_profiles")
    op.drop_table("document_accounting_profiles")
    op.drop_table("sales_invoice_items")
    op.drop_index("ix_sales_invoices_branch_status", table_name="sales_invoices")
    op.drop_table("sales_invoices")
    op.drop_table("purchase_receipt_items")
    op.drop_index("ix_purchase_receipts_branch_status", table_name="purchase_receipts")
    op.drop_table("purchase_receipts")
    op.drop_table("purchase_order_items")
    op.drop_index("ix_purchase_orders_branch_status", table_name="purchase_orders")
    op.drop_table("purchase_orders")

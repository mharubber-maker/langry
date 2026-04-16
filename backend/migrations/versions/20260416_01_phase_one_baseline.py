"""phase one baseline

Revision ID: 20260416_01
Revises:
Create Date: 2026-04-16
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision: str = "20260416_01"
down_revision: str | None = None
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "document_number_series",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=True),
        sa.Column("branch_id", sa.String(length=36), nullable=True),
        sa.Column("document_type", sa.String(length=50), nullable=False),
        sa.Column("series_code", sa.String(length=50), nullable=False),
        sa.Column("prefix", sa.String(length=30), nullable=True),
        sa.Column("suffix", sa.String(length=30), nullable=True),
        sa.Column("padding_length", sa.Integer(), nullable=False, server_default="6"),
        sa.Column("next_number", sa.BigInteger(), nullable=False, server_default="1"),
        sa.Column("reset_policy", sa.String(length=20), nullable=False, server_default="YEARLY"),
        sa.Column("fiscal_year", sa.Integer(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("created_by", sa.String(length=36), nullable=True),
        sa.Column("updated_by", sa.String(length=36), nullable=True),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("deleted_by", sa.String(length=36), nullable=True),
        sa.Column("delete_reason", sa.Text(), nullable=True),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint(
            "brand_id",
            "branch_id",
            "document_type",
            "series_code",
            "fiscal_year",
            name="uq_document_number_series_scope",
        ),
    )
    op.create_index(
        "ix_document_number_series_lookup",
        "document_number_series",
        ["brand_id", "branch_id", "document_type", "is_active"],
    )

    op.create_table(
        "document_status_history",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=True),
        sa.Column("document_type", sa.String(length=50), nullable=False),
        sa.Column("document_id", sa.String(length=36), nullable=False),
        sa.Column("old_status", sa.String(length=30), nullable=True),
        sa.Column("new_status", sa.String(length=30), nullable=False),
        sa.Column("change_reason", sa.Text(), nullable=True),
        sa.Column("changed_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("changed_by", sa.String(length=36), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("created_by", sa.String(length=36), nullable=True),
        sa.Column("updated_by", sa.String(length=36), nullable=True),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("deleted_by", sa.String(length=36), nullable=True),
        sa.Column("delete_reason", sa.Text(), nullable=True),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
    )
    op.create_index(
        "ix_document_status_history_doc",
        "document_status_history",
        ["document_type", "document_id", "changed_at"],
    )
    op.create_index(
        "ix_document_status_history_brand",
        "document_status_history",
        ["brand_id", "changed_at"],
    )

    op.create_table(
        "branches",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("company_id", sa.String(length=36), nullable=False),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("branch_type", sa.String(length=30), nullable=False, server_default="OPERATIONS"),
        sa.Column("phone", sa.String(length=30), nullable=True),
        sa.Column("address", sa.Text(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("created_by", sa.String(length=36), nullable=True),
        sa.Column("updated_by", sa.String(length=36), nullable=True),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("deleted_by", sa.String(length=36), nullable=True),
        sa.Column("delete_reason", sa.Text(), nullable=True),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("company_id", "code", name="uq_branches_company_code"),
    )
    op.create_index("ix_branches_company_active", "branches", ["company_id", "is_active"])

    op.create_table(
        "inventory_txn_types",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=50), nullable=False, unique=True),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("direction", sa.String(length=10), nullable=False),
        sa.Column("affects_cost", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("is_system", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("created_by", sa.String(length=36), nullable=True),
        sa.Column("updated_by", sa.String(length=36), nullable=True),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("deleted_by", sa.String(length=36), nullable=True),
        sa.Column("delete_reason", sa.Text(), nullable=True),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
    )

    op.create_table(
        "stock_transfers",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=True),
        sa.Column("branch_id", sa.String(length=36), sa.ForeignKey("branches.id"), nullable=True),
        sa.Column("transfer_no", sa.String(length=50), nullable=False),
        sa.Column("from_warehouse_id", sa.String(length=36), nullable=False),
        sa.Column("to_warehouse_id", sa.String(length=36), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("transfer_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("created_by", sa.String(length=36), nullable=True),
        sa.Column("updated_by", sa.String(length=36), nullable=True),
        sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("deleted_by", sa.String(length=36), nullable=True),
        sa.Column("delete_reason", sa.Text(), nullable=True),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.CheckConstraint("from_warehouse_id <> to_warehouse_id", name="ck_stock_transfers_distinct"),
        sa.UniqueConstraint("transfer_no", name="uq_stock_transfers_transfer_no"),
    )
    op.create_index("ix_stock_transfers_branch_status", "stock_transfers", ["branch_id", "status"])

    op.create_table(
        "stock_transfer_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("stock_transfer_id", sa.String(length=36), sa.ForeignKey("stock_transfers.id"), nullable=False),
        sa.Column("product_id", sa.String(length=36), nullable=False),
        sa.Column("quantity", sa.Float(), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("quantity > 0", name="ck_stock_transfer_items_qty_positive"),
    )

    op.create_table(
        "stock_counts",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("branch_id", sa.String(length=36), sa.ForeignKey("branches.id"), nullable=True),
        sa.Column("warehouse_id", sa.String(length=36), nullable=False),
        sa.Column("count_no", sa.String(length=50), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("count_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("count_no", name="uq_stock_counts_count_no"),
    )

    op.create_table(
        "stock_count_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("stock_count_id", sa.String(length=36), sa.ForeignKey("stock_counts.id"), nullable=False),
        sa.Column("product_id", sa.String(length=36), nullable=False),
        sa.Column("system_quantity", sa.Float(), nullable=False),
        sa.Column("counted_quantity", sa.Float(), nullable=False),
        sa.Column("variance_quantity", sa.Float(), nullable=False),
    )

    op.create_table(
        "inventory_adjustments",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("branch_id", sa.String(length=36), sa.ForeignKey("branches.id"), nullable=True),
        sa.Column("warehouse_id", sa.String(length=36), nullable=False),
        sa.Column("adjustment_no", sa.String(length=50), nullable=False),
        sa.Column("reason_code", sa.String(length=50), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("adjustment_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("adjustment_no", name="uq_inventory_adjustments_adjustment_no"),
    )
    op.create_index(
        "ix_inventory_adjustments_branch_status",
        "inventory_adjustments",
        ["branch_id", "status"],
    )

    op.create_table(
        "inventory_adjustment_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column(
            "inventory_adjustment_id",
            sa.String(length=36),
            sa.ForeignKey("inventory_adjustments.id"),
            nullable=False,
        ),
        sa.Column("product_id", sa.String(length=36), nullable=False),
        sa.Column("quantity_delta", sa.Float(), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("quantity_delta <> 0", name="ck_inventory_adjustment_items_non_zero"),
    )

    op.create_table(
        "purchase_requests",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("branch_id", sa.String(length=36), sa.ForeignKey("branches.id"), nullable=True),
        sa.Column("request_no", sa.String(length=50), nullable=False),
        sa.Column("requester_id", sa.String(length=36), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("request_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("request_no", name="uq_purchase_requests_request_no"),
    )
    op.create_index("ix_purchase_requests_branch_status", "purchase_requests", ["branch_id", "status"])

    op.create_table(
        "purchase_request_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column(
            "purchase_request_id",
            sa.String(length=36),
            sa.ForeignKey("purchase_requests.id"),
            nullable=False,
        ),
        sa.Column("product_id", sa.String(length=36), nullable=False),
        sa.Column("quantity", sa.Float(), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("quantity > 0", name="ck_purchase_request_items_qty_positive"),
    )

    op.create_table(
        "sales_orders",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("branch_id", sa.String(length=36), sa.ForeignKey("branches.id"), nullable=True),
        sa.Column("order_no", sa.String(length=50), nullable=False),
        sa.Column("customer_id", sa.String(length=36), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("order_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("order_no", name="uq_sales_orders_order_no"),
    )
    op.create_index("ix_sales_orders_branch_status", "sales_orders", ["branch_id", "status"])

    op.create_table(
        "sales_order_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("sales_order_id", sa.String(length=36), sa.ForeignKey("sales_orders.id"), nullable=False),
        sa.Column("product_id", sa.String(length=36), nullable=False),
        sa.Column("quantity", sa.Float(), nullable=False),
        sa.Column("unit_price", sa.Float(), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("quantity > 0", name="ck_sales_order_items_qty_positive"),
        sa.CheckConstraint("unit_price >= 0", name="ck_sales_order_items_price_non_negative"),
    )

    op.create_table(
        "account_types",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("normal_balance", sa.String(length=10), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.UniqueConstraint("code", name="uq_account_types_code"),
    )

    op.create_table(
        "accounts",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("account_type_id", sa.String(length=36), sa.ForeignKey("account_types.id"), nullable=False),
        sa.Column("parent_account_id", sa.String(length=36), sa.ForeignKey("accounts.id"), nullable=True),
        sa.Column("account_code", sa.String(length=50), nullable=False),
        sa.Column("account_name", sa.String(length=150), nullable=False),
        sa.Column("account_name_en", sa.String(length=150), nullable=True),
        sa.Column("account_level", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("is_leaf", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("allow_posting", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("currency_code", sa.String(length=10), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.UniqueConstraint("account_code", name="uq_accounts_account_code"),
    )

    op.create_table(
        "journal_entries",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("entry_no", sa.String(length=50), nullable=False),
        sa.Column("source_type", sa.String(length=50), nullable=False),
        sa.Column("source_id", sa.String(length=36), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("entry_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("reversal_of_entry_id", sa.String(length=36), sa.ForeignKey("journal_entries.id"), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("entry_no", name="uq_journal_entries_entry_no"),
    )
    op.create_index("ix_journal_entries_source", "journal_entries", ["source_type", "source_id"])

    op.create_table(
        "journal_entry_lines",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("journal_entry_id", sa.String(length=36), sa.ForeignKey("journal_entries.id"), nullable=False),
        sa.Column("account_id", sa.String(length=36), sa.ForeignKey("accounts.id"), nullable=False),
        sa.Column("cost_center_id", sa.String(length=36), nullable=True),
        sa.Column("debit", sa.Float(), nullable=False, server_default="0"),
        sa.Column("credit", sa.Float(), nullable=False, server_default="0"),
        sa.Column("memo", sa.Text(), nullable=True),
        sa.CheckConstraint("debit >= 0", name="ck_journal_entry_lines_debit_non_negative"),
        sa.CheckConstraint("credit >= 0", name="ck_journal_entry_lines_credit_non_negative"),
    )


def downgrade() -> None:
    op.drop_table("journal_entry_lines")
    op.drop_index("ix_journal_entries_source", table_name="journal_entries")
    op.drop_table("journal_entries")
    op.drop_table("accounts")
    op.drop_table("account_types")
    op.drop_table("sales_order_items")
    op.drop_index("ix_sales_orders_branch_status", table_name="sales_orders")
    op.drop_table("sales_orders")
    op.drop_table("purchase_request_items")
    op.drop_index("ix_purchase_requests_branch_status", table_name="purchase_requests")
    op.drop_table("purchase_requests")
    op.drop_table("inventory_adjustment_items")
    op.drop_index("ix_inventory_adjustments_branch_status", table_name="inventory_adjustments")
    op.drop_table("inventory_adjustments")
    op.drop_table("stock_count_items")
    op.drop_table("stock_counts")
    op.drop_table("stock_transfer_items")
    op.drop_index("ix_stock_transfers_branch_status", table_name="stock_transfers")
    op.drop_table("stock_transfers")
    op.drop_table("inventory_txn_types")
    op.drop_index("ix_branches_company_active", table_name="branches")
    op.drop_table("branches")
    op.drop_index("ix_document_status_history_brand", table_name="document_status_history")
    op.drop_index("ix_document_status_history_doc", table_name="document_status_history")
    op.drop_table("document_status_history")
    op.drop_index("ix_document_number_series_lookup", table_name="document_number_series")
    op.drop_table("document_number_series")

"""treasury_txns + attachments + audit_logs + approval workflows
+ price lists + sales returns + shipping + customer/supplier contacts

Revision ID: 20260418_12
Revises: 20260418_11
Create Date: 2026-04-18
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260418_12"
down_revision: str | None = "20260418_11"
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


_AUDIT_COLS = (
    sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    sa.Column("created_by", sa.String(length=36), nullable=True),
    sa.Column("updated_by", sa.String(length=36), nullable=True),
    sa.Column("deleted_at", sa.DateTime(timezone=True), nullable=True),
    sa.Column("deleted_by", sa.String(length=36), nullable=True),
    sa.Column("delete_reason", sa.Text(), nullable=True),
    sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
)


def upgrade() -> None:
    # ---------- treasury_txns (دفتر حركة الخزنة) ----------
    op.create_table(
        "treasury_txns",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=True),
        sa.Column("treasury_id", sa.String(length=36), nullable=False),
        sa.Column("payment_method_id", sa.String(length=36), nullable=True),
        sa.Column("parent_txn_id", sa.String(length=36), nullable=True),
        sa.Column("reversal_of_txn_id", sa.String(length=36), nullable=True),

        sa.Column("txn_no", sa.String(length=50), nullable=False),
        sa.Column("txn_date", sa.Date(), nullable=False),
        sa.Column("txn_type", sa.String(length=30), nullable=False),
        sa.Column("direction", sa.String(length=3), nullable=False),  # IN, OUT
        sa.Column("amount", sa.Numeric(18, 4), nullable=False),
        sa.Column("fee_amount", sa.Numeric(18, 4), nullable=False, server_default="0"),
        sa.Column("net_amount", sa.Numeric(18, 4), nullable=False),
        sa.Column("currency_code", sa.String(length=3), nullable=False, server_default="EGP"),
        sa.Column("exchange_rate", sa.Numeric(18, 8), nullable=False, server_default="1"),

        sa.Column("counterparty_type", sa.String(length=30), nullable=True),  # CUSTOMER, SUPPLIER, EMPLOYEE, OTHER
        sa.Column("counterparty_id", sa.String(length=36), nullable=True),
        sa.Column("reference_type", sa.String(length=50), nullable=True),
        sa.Column("reference_id", sa.String(length=36), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),

        sa.Column("posted", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("posted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("posted_by", sa.String(length=36), nullable=True),

        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("created_by", sa.String(length=36), nullable=True),
        sa.Column("updated_by", sa.String(length=36), nullable=True),

        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_treasury_txns_brand_id_brands"),
        sa.ForeignKeyConstraint(["treasury_id"], ["treasuries.id"], name="fk_treasury_txns_treasury_id_treasuries"),
        sa.ForeignKeyConstraint(["payment_method_id"], ["payment_methods.id"], name="fk_treasury_txns_payment_method_id_payment_methods"),
        sa.ForeignKeyConstraint(["parent_txn_id"], ["treasury_txns.id"], name="fk_treasury_txns_parent_txn_id_treasury_txns"),
        sa.ForeignKeyConstraint(["reversal_of_txn_id"], ["treasury_txns.id"], name="fk_treasury_txns_reversal_of_txn_id_treasury_txns"),
        sa.UniqueConstraint("treasury_id", "txn_no", name="uq_treasury_txns_treasury_txn_no"),
        sa.CheckConstraint("direction in ('IN','OUT')", name="ck_treasury_txns_direction"),
        sa.CheckConstraint("amount > 0", name="ck_treasury_txns_amount_positive"),
        sa.CheckConstraint("counterparty_type is null or counterparty_type in ('CUSTOMER','SUPPLIER','EMPLOYEE','BENEFICIARY','OTHER')", name="ck_treasury_txns_counterparty_type"),
    )
    op.create_index("ix_treasury_txns_lookup", "treasury_txns", ["treasury_id", "txn_date"])
    op.create_index("ix_treasury_txns_counterparty", "treasury_txns", ["counterparty_type", "counterparty_id"])
    op.create_index("ix_treasury_txns_reference", "treasury_txns", ["reference_type", "reference_id"])

    # ---------- attachments (polymorphic) ----------
    op.create_table(
        "attachments",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=True),
        sa.Column("entity_type", sa.String(length=50), nullable=False),
        sa.Column("entity_id", sa.String(length=36), nullable=False),
        sa.Column("file_name", sa.String(length=255), nullable=False),
        sa.Column("stored_file_name", sa.String(length=255), nullable=False),
        sa.Column("file_url", sa.Text(), nullable=False),
        sa.Column("mime_type", sa.String(length=100), nullable=False),
        sa.Column("file_size_bytes", sa.BigInteger(), nullable=False),
        sa.Column("checksum_sha256", sa.String(length=64), nullable=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("uploaded_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("uploaded_by", sa.String(length=36), nullable=True),
        *_AUDIT_COLS,
        sa.CheckConstraint("file_size_bytes > 0", name="ck_attachments_file_size_positive"),
    )
    op.create_index("ix_attachments_entity", "attachments", ["entity_type", "entity_id"])
    op.create_index("ix_attachments_brand", "attachments", ["brand_id"])

    # ---------- audit_logs ----------
    op.create_table(
        "audit_logs",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("table_name", sa.String(length=100), nullable=False),
        sa.Column("record_id", sa.String(length=36), nullable=False),
        sa.Column("action", sa.String(length=20), nullable=False),  # INSERT, UPDATE, DELETE
        sa.Column("old_data", sa.JSON(), nullable=True),
        sa.Column("new_data", sa.JSON(), nullable=True),
        sa.Column("changed_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("changed_by", sa.String(length=36), nullable=True),
        sa.Column("brand_id", sa.String(length=36), nullable=True),
        sa.Column("request_id", sa.String(length=64), nullable=True),
        sa.Column("ip_address", sa.String(length=64), nullable=True),
        sa.CheckConstraint("action in ('INSERT','UPDATE','DELETE','RESTORE')", name="ck_audit_logs_action"),
    )
    op.create_index("ix_audit_logs_record", "audit_logs", ["table_name", "record_id"])
    op.create_index("ix_audit_logs_changed_at", "audit_logs", ["changed_at"])
    op.create_index("ix_audit_logs_user", "audit_logs", ["changed_by"])

    # ---------- deleted_records_archive ----------
    op.create_table(
        "deleted_records_archive",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("source_table", sa.String(length=100), nullable=False),
        sa.Column("source_id", sa.String(length=36), nullable=False),
        sa.Column("operation_type", sa.String(length=30), nullable=False),  # SOFT_DELETE, HARD_DELETE, ARCHIVE
        sa.Column("record_data", sa.JSON(), nullable=False),
        sa.Column("archived_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("archived_by", sa.String(length=36), nullable=True),
        sa.Column("reason", sa.Text(), nullable=True),
    )
    op.create_index("ix_deleted_records_archive_source", "deleted_records_archive", ["source_table", "source_id"])

    # ---------- restore_requests ----------
    op.create_table(
        "restore_requests",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("source_table", sa.String(length=100), nullable=False),
        sa.Column("source_id", sa.String(length=36), nullable=False),
        sa.Column("requested_by", sa.String(length=36), nullable=False),
        sa.Column("requested_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("approved_by", sa.String(length=36), nullable=True),
        sa.Column("approved_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("status", sa.String(length=20), nullable=False, server_default="PENDING"),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column("decision_notes", sa.Text(), nullable=True),
        sa.ForeignKeyConstraint(["requested_by"], ["users.id"], name="fk_restore_requests_requested_by_users"),
        sa.ForeignKeyConstraint(["approved_by"], ["users.id"], name="fk_restore_requests_approved_by_users"),
        sa.CheckConstraint("status in ('PENDING','APPROVED','REJECTED','EXECUTED','CANCELED')", name="ck_restore_requests_status"),
    )

    # ---------- approval_requests ----------
    op.create_table(
        "approval_requests",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=True),
        sa.Column("entity_type", sa.String(length=50), nullable=False),
        sa.Column("entity_id", sa.String(length=36), nullable=False),
        sa.Column("request_no", sa.String(length=50), nullable=False),
        sa.Column("submitted_by", sa.String(length=36), nullable=False),
        sa.Column("submitted_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("current_step_no", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("status", sa.String(length=20), nullable=False, server_default="PENDING"),
        sa.Column("decision_notes", sa.Text(), nullable=True),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["submitted_by"], ["users.id"], name="fk_approval_requests_submitted_by_users"),
        sa.CheckConstraint("status in ('PENDING','APPROVED','REJECTED','CANCELED')", name="ck_approval_requests_status"),
    )
    op.create_index("ix_approval_requests_entity", "approval_requests", ["entity_type", "entity_id"])

    # ---------- approval_request_steps ----------
    op.create_table(
        "approval_request_steps",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("approval_request_id", sa.String(length=36), nullable=False),
        sa.Column("step_no", sa.Integer(), nullable=False),
        sa.Column("approver_user_id", sa.String(length=36), nullable=True),
        sa.Column("approver_role_code", sa.String(length=50), nullable=True),
        sa.Column("status", sa.String(length=20), nullable=False, server_default="PENDING"),
        sa.Column("acted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("comments", sa.Text(), nullable=True),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["approval_request_id"], ["approval_requests.id"], name="fk_approval_request_steps_approval_request_id_approval_requests", ondelete="CASCADE"),
        sa.UniqueConstraint("approval_request_id", "step_no", name="uq_approval_request_steps_step"),
        sa.CheckConstraint("status in ('PENDING','APPROVED','REJECTED','SKIPPED')", name="ck_approval_request_steps_status"),
    )

    # ---------- price_lists ----------
    op.create_table(
        "price_lists",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=False),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("name_ar", sa.String(length=150), nullable=True),
        sa.Column("currency_code", sa.String(length=3), nullable=False, server_default="EGP"),
        sa.Column("price_type", sa.String(length=20), nullable=False, server_default="SELLING"),  # SELLING, COST
        sa.Column("effective_from", sa.Date(), nullable=False),
        sa.Column("effective_to", sa.Date(), nullable=True),
        sa.Column("status", sa.String(length=20), nullable=False, server_default="DRAFT"),
        sa.Column("is_default", sa.Boolean(), nullable=False, server_default=sa.false()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_price_lists_brand_id_brands"),
        sa.UniqueConstraint("brand_id", "code", name="uq_price_lists_brand_code"),
        sa.CheckConstraint("status in ('DRAFT','ACTIVE','INACTIVE','ARCHIVED')", name="ck_price_lists_status"),
        sa.CheckConstraint("price_type in ('SELLING','COST','SPECIAL')", name="ck_price_lists_price_type"),
    )

    # ---------- price_list_items ----------
    op.create_table(
        "price_list_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("price_list_id", sa.String(length=36), nullable=False),
        sa.Column("sku_id", sa.String(length=36), nullable=False),
        sa.Column("unit_price", sa.Numeric(18, 4), nullable=False),
        sa.Column("min_qty", sa.Numeric(18, 4), nullable=False, server_default="1"),
        sa.Column("max_qty", sa.Numeric(18, 4), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["price_list_id"], ["price_lists.id"], name="fk_price_list_items_price_list_id_price_lists", ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["sku_id"], ["skus.id"], name="fk_price_list_items_sku_id_skus"),
        sa.UniqueConstraint("price_list_id", "sku_id", name="uq_price_list_items_list_sku"),
        sa.CheckConstraint("unit_price >= 0", name="ck_price_list_items_price_nonneg"),
    )
    op.create_index("ix_price_list_items_sku", "price_list_items", ["sku_id"])

    # ---------- customer_price_list_assignments ----------
    op.create_table(
        "customer_price_list_assignments",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("customer_id", sa.String(length=36), nullable=False),
        sa.Column("price_list_id", sa.String(length=36), nullable=False),
        sa.Column("priority", sa.Integer(), nullable=False, server_default="100"),
        sa.Column("effective_from", sa.Date(), nullable=False),
        sa.Column("effective_to", sa.Date(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["customer_id"], ["customers.id"], name="fk_customer_price_list_assignments_customer_id_customers"),
        sa.ForeignKeyConstraint(["price_list_id"], ["price_lists.id"], name="fk_customer_price_list_assignments_price_list_id_price_lists"),
    )
    op.create_index("ix_customer_price_list_assignments_customer", "customer_price_list_assignments", ["customer_id", "is_active"])

    # ---------- annual_discount_schemes ----------
    op.create_table(
        "annual_discount_schemes",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=True),
        sa.Column("scheme_code", sa.String(length=30), nullable=False),
        sa.Column("scheme_name", sa.String(length=150), nullable=False),
        sa.Column("scheme_name_ar", sa.String(length=150), nullable=True),
        sa.Column("settlement_month", sa.Integer(), nullable=False),  # 1-12
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_annual_discount_schemes_brand_id_brands"),
        sa.UniqueConstraint("brand_id", "scheme_code", name="uq_annual_discount_schemes_brand_code"),
        sa.CheckConstraint("settlement_month between 1 and 12", name="ck_annual_discount_schemes_month"),
    )

    # ---------- annual_discount_tiers ----------
    op.create_table(
        "annual_discount_tiers",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("scheme_id", sa.String(length=36), nullable=False),
        sa.Column("tier_no", sa.Integer(), nullable=False),
        sa.Column("min_amount", sa.Numeric(18, 4), nullable=False),
        sa.Column("max_amount", sa.Numeric(18, 4), nullable=True),
        sa.Column("discount_percent", sa.Numeric(7, 4), nullable=False),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["scheme_id"], ["annual_discount_schemes.id"], name="fk_annual_discount_tiers_scheme_id_annual_discount_schemes", ondelete="CASCADE"),
        sa.UniqueConstraint("scheme_id", "tier_no", name="uq_annual_discount_tiers_scheme_tier"),
        sa.CheckConstraint("min_amount >= 0", name="ck_annual_discount_tiers_min_nonneg"),
        sa.CheckConstraint("discount_percent >= 0 and discount_percent <= 100", name="ck_annual_discount_tiers_percent_range"),
    )

    # ---------- sales_returns ----------
    op.create_table(
        "sales_returns",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=False),
        sa.Column("branch_id", sa.String(length=36), nullable=True),
        sa.Column("customer_id", sa.String(length=36), nullable=False),
        sa.Column("sales_invoice_id", sa.String(length=36), nullable=True),
        sa.Column("warehouse_id", sa.String(length=36), nullable=True),
        sa.Column("return_no", sa.String(length=50), nullable=False),
        sa.Column("return_date", sa.Date(), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("return_reason", sa.String(length=50), nullable=True),
        sa.Column("gross_total", sa.Numeric(18, 2), nullable=False, server_default="0"),
        sa.Column("total_discount", sa.Numeric(18, 2), nullable=False, server_default="0"),
        sa.Column("net_total", sa.Numeric(18, 2), nullable=False, server_default="0"),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("approved_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("approved_by", sa.String(length=36), nullable=True),
        sa.Column("posted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("posted_by", sa.String(length=36), nullable=True),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_sales_returns_brand_id_brands"),
        sa.ForeignKeyConstraint(["customer_id"], ["customers.id"], name="fk_sales_returns_customer_id_customers"),
        sa.UniqueConstraint("brand_id", "return_no", name="uq_sales_returns_brand_no"),
    )
    op.create_index("ix_sales_returns_customer", "sales_returns", ["customer_id", "return_date"])

    op.create_table(
        "sales_return_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("sales_return_id", sa.String(length=36), nullable=False),
        sa.Column("line_no", sa.Integer(), nullable=False),
        sa.Column("sku_id", sa.String(length=36), nullable=False),
        sa.Column("qty", sa.Numeric(18, 4), nullable=False),
        sa.Column("unit_price", sa.Numeric(18, 4), nullable=False),
        sa.Column("line_total", sa.Numeric(18, 4), nullable=False),
        sa.Column("notes", sa.Text(), nullable=True),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["sales_return_id"], ["sales_returns.id"], name="fk_sales_return_items_sales_return_id_sales_returns", ondelete="CASCADE"),
        sa.UniqueConstraint("sales_return_id", "line_no", name="uq_sales_return_items_line"),
        sa.CheckConstraint("qty > 0", name="ck_sales_return_items_qty_positive"),
    )

    # ---------- purchase_returns ----------
    op.create_table(
        "purchase_returns",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=False),
        sa.Column("supplier_id", sa.String(length=36), nullable=False),
        sa.Column("purchase_receipt_id", sa.String(length=36), nullable=True),
        sa.Column("warehouse_id", sa.String(length=36), nullable=True),
        sa.Column("return_no", sa.String(length=50), nullable=False),
        sa.Column("return_date", sa.Date(), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("return_reason", sa.String(length=50), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_purchase_returns_brand_id_brands"),
        sa.ForeignKeyConstraint(["supplier_id"], ["suppliers.id"], name="fk_purchase_returns_supplier_id_suppliers"),
        sa.UniqueConstraint("brand_id", "return_no", name="uq_purchase_returns_brand_no"),
    )

    op.create_table(
        "purchase_return_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("purchase_return_id", sa.String(length=36), nullable=False),
        sa.Column("line_no", sa.Integer(), nullable=False),
        sa.Column("material_id", sa.String(length=36), nullable=False),
        sa.Column("uom_id", sa.String(length=36), nullable=False),
        sa.Column("qty", sa.Numeric(18, 4), nullable=False),
        sa.Column("unit_cost", sa.Numeric(18, 6), nullable=False),
        sa.Column("line_total", sa.Numeric(18, 4), nullable=False),
        sa.Column("notes", sa.Text(), nullable=True),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["purchase_return_id"], ["purchase_returns.id"], name="fk_purchase_return_items_purchase_return_id_purchase_returns", ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["material_id"], ["materials.id"], name="fk_purchase_return_items_material_id_materials"),
        sa.ForeignKeyConstraint(["uom_id"], ["units_of_measure.id"], name="fk_purchase_return_items_uom_id_units_of_measure"),
        sa.UniqueConstraint("purchase_return_id", "line_no", name="uq_purchase_return_items_line"),
        sa.CheckConstraint("qty > 0", name="ck_purchase_return_items_qty_positive"),
    )

    # ---------- shipping_providers ----------
    op.create_table(
        "shipping_providers",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("name_ar", sa.String(length=150), nullable=True),
        sa.Column("contact_phone", sa.String(length=30), nullable=True),
        sa.Column("api_endpoint", sa.String(length=500), nullable=True),
        sa.Column("supports_cod", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.UniqueConstraint("code", name="uq_shipping_providers_code"),
    )

    # ---------- shipping_orders ----------
    op.create_table(
        "shipping_orders",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=False),
        sa.Column("sales_invoice_id", sa.String(length=36), nullable=True),
        sa.Column("sales_order_id", sa.String(length=36), nullable=True),
        sa.Column("customer_id", sa.String(length=36), nullable=False),
        sa.Column("shipping_provider_id", sa.String(length=36), nullable=True),

        sa.Column("shipping_no", sa.String(length=50), nullable=False),
        sa.Column("shipping_date", sa.Date(), nullable=False),
        sa.Column("expected_delivery_date", sa.Date(), nullable=True),
        sa.Column("actual_delivery_date", sa.Date(), nullable=True),

        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("waybill_no", sa.String(length=100), nullable=True),
        sa.Column("courier_name", sa.String(length=150), nullable=True),
        sa.Column("recipient_name", sa.String(length=150), nullable=True),
        sa.Column("recipient_phone", sa.String(length=30), nullable=True),
        sa.Column("recipient_address", sa.Text(), nullable=True),
        sa.Column("city_id", sa.String(length=36), nullable=True),

        sa.Column("shipping_cost", sa.Numeric(18, 4), nullable=False, server_default="0"),
        sa.Column("cod_amount", sa.Numeric(18, 4), nullable=False, server_default="0"),
        sa.Column("cod_collected_amount", sa.Numeric(18, 4), nullable=False, server_default="0"),
        sa.Column("cod_settlement_status", sa.String(length=20), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_shipping_orders_brand_id_brands"),
        sa.ForeignKeyConstraint(["customer_id"], ["customers.id"], name="fk_shipping_orders_customer_id_customers"),
        sa.ForeignKeyConstraint(["shipping_provider_id"], ["shipping_providers.id"], name="fk_shipping_orders_shipping_provider_id_shipping_providers"),
        sa.UniqueConstraint("brand_id", "shipping_no", name="uq_shipping_orders_brand_no"),
        sa.CheckConstraint("status in ('DRAFT','READY','IN_TRANSIT','DELIVERED','RETURNED','CANCELED','FAILED')", name="ck_shipping_orders_status"),
    )

    op.create_table(
        "shipping_tracking_events",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("shipping_order_id", sa.String(length=36), nullable=False),
        sa.Column("event_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("event_code", sa.String(length=50), nullable=False),
        sa.Column("event_description", sa.Text(), nullable=True),
        sa.Column("location", sa.String(length=200), nullable=True),
        sa.Column("recorded_by", sa.String(length=36), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.ForeignKeyConstraint(["shipping_order_id"], ["shipping_orders.id"], name="fk_shipping_tracking_events_shipping_order_id_shipping_orders", ondelete="CASCADE"),
    )
    op.create_index("ix_shipping_tracking_events_order", "shipping_tracking_events", ["shipping_order_id", "event_at"])

    # ---------- customer_contacts + addresses ----------
    op.create_table(
        "customer_contacts",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("customer_id", sa.String(length=36), nullable=False),
        sa.Column("contact_name", sa.String(length=150), nullable=False),
        sa.Column("position", sa.String(length=100), nullable=True),
        sa.Column("phone", sa.String(length=30), nullable=True),
        sa.Column("mobile", sa.String(length=30), nullable=True),
        sa.Column("email", sa.String(length=200), nullable=True),
        sa.Column("is_primary", sa.Boolean(), nullable=False, server_default=sa.false()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["customer_id"], ["customers.id"], name="fk_customer_contacts_customer_id_customers", ondelete="CASCADE"),
    )

    op.create_table(
        "customer_addresses",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("customer_id", sa.String(length=36), nullable=False),
        sa.Column("address_type", sa.String(length=20), nullable=False, server_default="SHIPPING"),
        sa.Column("country_id", sa.String(length=36), nullable=True),
        sa.Column("governorate_id", sa.String(length=36), nullable=True),
        sa.Column("city_id", sa.String(length=36), nullable=True),
        sa.Column("street", sa.Text(), nullable=True),
        sa.Column("building", sa.String(length=100), nullable=True),
        sa.Column("postal_code", sa.String(length=20), nullable=True),
        sa.Column("is_default", sa.Boolean(), nullable=False, server_default=sa.false()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["customer_id"], ["customers.id"], name="fk_customer_addresses_customer_id_customers", ondelete="CASCADE"),
        sa.CheckConstraint("address_type in ('SHIPPING','BILLING','BOTH')", name="ck_customer_addresses_type"),
    )

    op.create_table(
        "supplier_contacts",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("supplier_id", sa.String(length=36), nullable=False),
        sa.Column("contact_name", sa.String(length=150), nullable=False),
        sa.Column("position", sa.String(length=100), nullable=True),
        sa.Column("phone", sa.String(length=30), nullable=True),
        sa.Column("mobile", sa.String(length=30), nullable=True),
        sa.Column("email", sa.String(length=200), nullable=True),
        sa.Column("is_primary", sa.Boolean(), nullable=False, server_default=sa.false()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["supplier_id"], ["suppliers.id"], name="fk_supplier_contacts_supplier_id_suppliers", ondelete="CASCADE"),
    )

    op.create_table(
        "supplier_addresses",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("supplier_id", sa.String(length=36), nullable=False),
        sa.Column("address_type", sa.String(length=20), nullable=False, server_default="MAIN"),
        sa.Column("country_id", sa.String(length=36), nullable=True),
        sa.Column("governorate_id", sa.String(length=36), nullable=True),
        sa.Column("city_id", sa.String(length=36), nullable=True),
        sa.Column("street", sa.Text(), nullable=True),
        sa.Column("building", sa.String(length=100), nullable=True),
        sa.Column("postal_code", sa.String(length=20), nullable=True),
        sa.Column("is_default", sa.Boolean(), nullable=False, server_default=sa.false()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["supplier_id"], ["suppliers.id"], name="fk_supplier_addresses_supplier_id_suppliers", ondelete="CASCADE"),
    )

    # ---------- إضافة customer/supplier credit fields ----------
    with op.batch_alter_table("customers") as batch_op:
        batch_op.add_column(sa.Column("credit_limit", sa.Numeric(18, 4), nullable=True))
        batch_op.add_column(sa.Column("payment_term_id", sa.String(length=36), nullable=True))
        batch_op.add_column(sa.Column("annual_discount_enabled", sa.Boolean(), nullable=False, server_default=sa.false()))
        batch_op.add_column(sa.Column("customer_type", sa.String(length=30), nullable=True))
        batch_op.add_column(sa.Column("tax_no", sa.String(length=50), nullable=True))

    with op.batch_alter_table("suppliers") as batch_op:
        batch_op.add_column(sa.Column("payment_term_id", sa.String(length=36), nullable=True))
        batch_op.add_column(sa.Column("delivery_lead_time_days", sa.Integer(), nullable=True))
        batch_op.add_column(sa.Column("evaluation_score", sa.Numeric(5, 2), nullable=True))
        sa.Column("tax_no", sa.String(length=50), nullable=True)


def downgrade() -> None:
    with op.batch_alter_table("customers") as batch_op:
        batch_op.drop_column("tax_no")
        batch_op.drop_column("customer_type")
        batch_op.drop_column("annual_discount_enabled")
        batch_op.drop_column("payment_term_id")
        batch_op.drop_column("credit_limit")

    with op.batch_alter_table("suppliers") as batch_op:
        batch_op.drop_column("evaluation_score")
        batch_op.drop_column("delivery_lead_time_days")
        batch_op.drop_column("payment_term_id")

    op.drop_table("supplier_addresses")
    op.drop_table("supplier_contacts")
    op.drop_table("customer_addresses")
    op.drop_table("customer_contacts")
    op.drop_table("shipping_tracking_events")
    op.drop_table("shipping_orders")
    op.drop_table("shipping_providers")
    op.drop_table("purchase_return_items")
    op.drop_table("purchase_returns")
    op.drop_table("sales_return_items")
    op.drop_table("sales_returns")
    op.drop_table("annual_discount_tiers")
    op.drop_table("annual_discount_schemes")
    op.drop_table("customer_price_list_assignments")
    op.drop_table("price_list_items")
    op.drop_table("price_lists")
    op.drop_table("approval_request_steps")
    op.drop_table("approval_requests")
    op.drop_table("restore_requests")
    op.drop_table("deleted_records_archive")
    op.drop_table("audit_logs")
    op.drop_table("attachments")
    op.drop_table("treasury_txns")

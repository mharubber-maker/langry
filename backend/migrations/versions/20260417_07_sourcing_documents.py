"""sourcing documents

Revision ID: 20260417_07
Revises: 20260416_06
Create Date: 2026-04-17
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260417_07"
down_revision: str | None = "20260416_06"
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "request_for_quotations",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column(
            "purchase_request_id",
            sa.String(length=36),
            sa.ForeignKey("purchase_requests.id"),
            nullable=False,
        ),
        sa.Column("rfq_no", sa.String(length=50), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("issue_date", sa.DateTime(timezone=True), nullable=True),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("rfq_no", name="uq_request_for_quotations_rfq_no"),
    )
    op.create_index(
        "ix_request_for_quotations_request_status",
        "request_for_quotations",
        ["purchase_request_id", "status"],
    )

    op.create_table(
        "request_for_quotation_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("rfq_id", sa.String(length=36), sa.ForeignKey("request_for_quotations.id"), nullable=False),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("quantity", sa.Float(), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("quantity > 0", name="ck_request_for_quotation_items_qty_positive"),
    )

    op.create_table(
        "supplier_quotations",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("rfq_id", sa.String(length=36), sa.ForeignKey("request_for_quotations.id"), nullable=False),
        sa.Column("supplier_id", sa.String(length=36), sa.ForeignKey("suppliers.id"), nullable=False),
        sa.Column("quotation_no", sa.String(length=50), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("currency_code", sa.String(length=3), nullable=False, server_default="EGP"),
        sa.Column("quoted_date", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("quotation_no", name="uq_supplier_quotations_quotation_no"),
    )
    op.create_index(
        "ix_supplier_quotations_rfq_supplier_status",
        "supplier_quotations",
        ["rfq_id", "supplier_id", "status"],
    )

    op.create_table(
        "supplier_quotation_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column(
            "supplier_quotation_id",
            sa.String(length=36),
            sa.ForeignKey("supplier_quotations.id"),
            nullable=False,
        ),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("quantity", sa.Float(), nullable=False),
        sa.Column("unit_price", sa.Float(), nullable=False),
        sa.Column("lead_time_days", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("quantity > 0", name="ck_supplier_quotation_items_qty_positive"),
        sa.CheckConstraint("unit_price >= 0", name="ck_supplier_quotation_items_price_non_negative"),
        sa.CheckConstraint("lead_time_days >= 0", name="ck_supplier_quotation_items_lead_time_non_negative"),
    )

    op.add_column(
        "purchase_orders",
        sa.Column("supplier_quotation_id", sa.String(length=36), nullable=True),
    )
    op.create_foreign_key(
        "fk_purchase_orders_supplier_quotation_id",
        "purchase_orders",
        "supplier_quotations",
        ["supplier_quotation_id"],
        ["id"],
    )


def downgrade() -> None:
    op.drop_constraint("fk_purchase_orders_supplier_quotation_id", "purchase_orders", type_="foreignkey")
    op.drop_column("purchase_orders", "supplier_quotation_id")
    op.drop_table("supplier_quotation_items")
    op.drop_index("ix_supplier_quotations_rfq_supplier_status", table_name="supplier_quotations")
    op.drop_table("supplier_quotations")
    op.drop_table("request_for_quotation_items")
    op.drop_index("ix_request_for_quotations_request_status", table_name="request_for_quotations")
    op.drop_table("request_for_quotations")

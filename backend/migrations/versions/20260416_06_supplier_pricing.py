"""supplier pricing layer

Revision ID: 20260416_06
Revises: 20260416_05
Create Date: 2026-04-16
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260416_06"
down_revision: str | None = "20260416_05"
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "supplier_product_prices",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("supplier_id", sa.String(length=36), sa.ForeignKey("suppliers.id"), nullable=False),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("unit_price", sa.Float(), nullable=False),
        sa.Column("currency_code", sa.String(length=3), nullable=False, server_default="EGP"),
        sa.Column("minimum_order_qty", sa.Float(), nullable=False, server_default="1"),
        sa.Column("lead_time_days", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("valid_from", sa.DateTime(timezone=True), nullable=True),
        sa.Column("valid_to", sa.DateTime(timezone=True), nullable=True),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.CheckConstraint("unit_price >= 0", name="ck_supplier_product_prices_price_non_negative"),
        sa.CheckConstraint(
            "minimum_order_qty > 0",
            name="ck_supplier_product_prices_min_qty_positive",
        ),
        sa.CheckConstraint(
            "lead_time_days >= 0",
            name="ck_supplier_product_prices_lead_time_non_negative",
        ),
    )
    op.create_index(
        "ix_supplier_product_prices_lookup",
        "supplier_product_prices",
        ["supplier_id", "product_id", "is_active"],
    )
    op.create_index(
        "ix_supplier_product_prices_product_active",
        "supplier_product_prices",
        ["product_id", "is_active"],
    )


def downgrade() -> None:
    op.drop_index("ix_supplier_product_prices_product_active", table_name="supplier_product_prices")
    op.drop_index("ix_supplier_product_prices_lookup", table_name="supplier_product_prices")
    op.drop_table("supplier_product_prices")

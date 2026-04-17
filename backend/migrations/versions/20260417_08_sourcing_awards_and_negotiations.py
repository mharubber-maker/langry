"""sourcing awards and negotiations

Revision ID: 20260417_08
Revises: 20260417_07
Create Date: 2026-04-17
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260417_08"
down_revision: str | None = "20260417_07"
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "supplier_quotation_negotiation_rounds",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column(
            "supplier_quotation_id",
            sa.String(length=36),
            sa.ForeignKey("supplier_quotations.id"),
            nullable=False,
        ),
        sa.Column("round_no", sa.Integer(), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("negotiated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("negotiated_by", sa.String(length=36), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
    )
    op.create_index(
        "ix_supplier_quotation_negotiation_rounds_quote_round",
        "supplier_quotation_negotiation_rounds",
        ["supplier_quotation_id", "round_no"],
        unique=True,
    )

    op.create_table(
        "supplier_quotation_negotiation_round_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column(
            "negotiation_round_id",
            sa.String(length=36),
            sa.ForeignKey("supplier_quotation_negotiation_rounds.id"),
            nullable=False,
        ),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("unit_price", sa.Float(), nullable=False),
        sa.Column("lead_time_days", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("unit_price >= 0", name="ck_supplier_quotation_negotiation_items_price_non_negative"),
        sa.CheckConstraint(
            "lead_time_days >= 0",
            name="ck_supplier_quotation_negotiation_items_lead_time_non_negative",
        ),
    )

    op.create_table(
        "supplier_quotation_awards",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("rfq_id", sa.String(length=36), sa.ForeignKey("request_for_quotations.id"), nullable=False),
        sa.Column(
            "supplier_quotation_id",
            sa.String(length=36),
            sa.ForeignKey("supplier_quotations.id"),
            nullable=False,
        ),
        sa.Column("price_score", sa.Float(), nullable=False),
        sa.Column("lead_time_score", sa.Float(), nullable=False),
        sa.Column("total_score", sa.Float(), nullable=False),
        sa.Column("award_reason", sa.Text(), nullable=True),
        sa.Column("awarded_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("awarded_by", sa.String(length=36), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
    )
    op.create_index("ix_supplier_quotation_awards_rfq", "supplier_quotation_awards", ["rfq_id"], unique=True)
    op.create_index(
        "ix_supplier_quotation_awards_quotation",
        "supplier_quotation_awards",
        ["supplier_quotation_id"],
        unique=True,
    )


def downgrade() -> None:
    op.drop_index("ix_supplier_quotation_awards_quotation", table_name="supplier_quotation_awards")
    op.drop_index("ix_supplier_quotation_awards_rfq", table_name="supplier_quotation_awards")
    op.drop_table("supplier_quotation_awards")
    op.drop_table("supplier_quotation_negotiation_round_items")
    op.drop_index(
        "ix_supplier_quotation_negotiation_rounds_quote_round",
        table_name="supplier_quotation_negotiation_rounds",
    )
    op.drop_table("supplier_quotation_negotiation_rounds")

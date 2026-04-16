"""manufacturing definitions

Revision ID: 20260416_05
Revises: 20260416_04
Create Date: 2026-04-16
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260416_05"
down_revision: str | None = "20260416_04"
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "bills_of_materials",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("code", sa.String(length=50), nullable=False),
        sa.Column("version_no", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("base_quantity", sa.Float(), nullable=False, server_default="1"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("effective_from", sa.DateTime(timezone=True), nullable=True),
        sa.Column("effective_to", sa.DateTime(timezone=True), nullable=True),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("code", name="uq_bills_of_materials_code"),
        sa.CheckConstraint("base_quantity > 0", name="ck_bills_of_materials_base_qty_positive"),
    )
    op.create_index(
        "ix_bills_of_materials_product_active",
        "bills_of_materials",
        ["product_id", "is_active"],
    )

    op.create_table(
        "bill_of_material_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column(
            "bill_of_material_id",
            sa.String(length=36),
            sa.ForeignKey("bills_of_materials.id"),
            nullable=False,
        ),
        sa.Column("component_product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("quantity", sa.Float(), nullable=False),
        sa.Column("scrap_factor", sa.Float(), nullable=False, server_default="0"),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("quantity > 0", name="ck_bill_of_material_items_qty_positive"),
        sa.CheckConstraint("scrap_factor >= 0", name="ck_bill_of_material_items_scrap_non_negative"),
    )

    op.create_table(
        "production_routings",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("code", sa.String(length=50), nullable=False),
        sa.Column("version_no", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("effective_from", sa.DateTime(timezone=True), nullable=True),
        sa.Column("effective_to", sa.DateTime(timezone=True), nullable=True),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("code", name="uq_production_routings_code"),
    )
    op.create_index(
        "ix_production_routings_product_active",
        "production_routings",
        ["product_id", "is_active"],
    )

    op.create_table(
        "production_routing_steps",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column(
            "production_routing_id",
            sa.String(length=36),
            sa.ForeignKey("production_routings.id"),
            nullable=False,
        ),
        sa.Column("sequence_no", sa.Integer(), nullable=False),
        sa.Column("step_code", sa.String(length=50), nullable=False),
        sa.Column("step_name", sa.String(length=150), nullable=False),
        sa.Column("work_center_code", sa.String(length=50), nullable=True),
        sa.Column("setup_minutes", sa.Float(), nullable=False, server_default="0"),
        sa.Column("run_minutes", sa.Float(), nullable=False, server_default="0"),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("sequence_no > 0", name="ck_production_routing_steps_sequence_positive"),
        sa.CheckConstraint("setup_minutes >= 0", name="ck_production_routing_steps_setup_non_negative"),
        sa.CheckConstraint("run_minutes >= 0", name="ck_production_routing_steps_run_non_negative"),
    )


def downgrade() -> None:
    op.drop_table("production_routing_steps")
    op.drop_index("ix_production_routings_product_active", table_name="production_routings")
    op.drop_table("production_routings")
    op.drop_table("bill_of_material_items")
    op.drop_index("ix_bills_of_materials_product_active", table_name="bills_of_materials")
    op.drop_table("bills_of_materials")

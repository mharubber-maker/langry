"""production and costing core

Revision ID: 20260416_04
Revises: 20260416_03
Create Date: 2026-04-16
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260416_04"
down_revision: str | None = "20260416_03"
branch_labels: Sequence[str] | None = None
depends_on: Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "production_orders",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("branch_id", sa.String(length=36), sa.ForeignKey("branches.id"), nullable=True),
        sa.Column("order_no", sa.String(length=50), nullable=False),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("warehouse_id", sa.String(length=36), sa.ForeignKey("warehouses.id"), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("planned_quantity", sa.Float(), nullable=False),
        sa.Column("received_quantity", sa.Float(), nullable=False, server_default="0"),
        sa.Column("order_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("due_date", sa.DateTime(timezone=True), nullable=True),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("order_no", name="uq_production_orders_order_no"),
        sa.CheckConstraint("planned_quantity > 0", name="ck_production_orders_qty_positive"),
    )
    op.create_index("ix_production_orders_branch_status", "production_orders", ["branch_id", "status"])

    op.create_table(
        "material_issues",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("branch_id", sa.String(length=36), sa.ForeignKey("branches.id"), nullable=True),
        sa.Column("production_order_id", sa.String(length=36), sa.ForeignKey("production_orders.id"), nullable=False),
        sa.Column("warehouse_id", sa.String(length=36), sa.ForeignKey("warehouses.id"), nullable=False),
        sa.Column("issue_no", sa.String(length=50), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("issue_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("issue_no", name="uq_material_issues_issue_no"),
    )
    op.create_index("ix_material_issues_branch_status", "material_issues", ["branch_id", "status"])

    op.create_table(
        "material_issue_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("material_issue_id", sa.String(length=36), sa.ForeignKey("material_issues.id"), nullable=False),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("quantity_issued", sa.Float(), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("quantity_issued > 0", name="ck_material_issue_items_qty_positive"),
    )

    op.create_table(
        "production_receipts",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("branch_id", sa.String(length=36), sa.ForeignKey("branches.id"), nullable=True),
        sa.Column("production_order_id", sa.String(length=36), sa.ForeignKey("production_orders.id"), nullable=False),
        sa.Column("warehouse_id", sa.String(length=36), sa.ForeignKey("warehouses.id"), nullable=False),
        sa.Column("receipt_no", sa.String(length=50), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="DRAFT"),
        sa.Column("receipt_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("receipt_no", name="uq_production_receipts_receipt_no"),
    )
    op.create_index(
        "ix_production_receipts_branch_status",
        "production_receipts",
        ["branch_id", "status"],
    )

    op.create_table(
        "production_receipt_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column(
            "production_receipt_id",
            sa.String(length=36),
            sa.ForeignKey("production_receipts.id"),
            nullable=False,
        ),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column("quantity_received", sa.Float(), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.CheckConstraint("quantity_received > 0", name="ck_production_receipt_items_qty_positive"),
    )

    op.create_table(
        "qc_inspections",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("production_order_id", sa.String(length=36), sa.ForeignKey("production_orders.id"), nullable=False),
        sa.Column(
            "production_receipt_id",
            sa.String(length=36),
            sa.ForeignKey("production_receipts.id"),
            nullable=True,
        ),
        sa.Column("inspection_no", sa.String(length=50), nullable=False),
        sa.Column("decision", sa.String(length=20), nullable=False, server_default="PENDING"),
        sa.Column("accepted_quantity", sa.Float(), nullable=False, server_default="0"),
        sa.Column("rejected_quantity", sa.Float(), nullable=False, server_default="0"),
        sa.Column("inspection_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("inspection_no", name="uq_qc_inspections_inspection_no"),
    )
    op.create_index(
        "ix_qc_inspections_order_decision",
        "qc_inspections",
        ["production_order_id", "decision"],
    )

    op.create_table(
        "cost_centers",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("parent_cost_center_id", sa.String(length=36), sa.ForeignKey("cost_centers.id"), nullable=True),
        sa.Column("cost_center_type", sa.String(length=30), nullable=False, server_default="PRODUCTION"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("code", name="uq_cost_centers_code"),
    )
    op.create_index("ix_cost_centers_type_active", "cost_centers", ["cost_center_type", "is_active"])

    op.create_table(
        "cost_elements",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("element_type", sa.String(length=30), nullable=False, server_default="MATERIAL"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
        sa.UniqueConstraint("code", name="uq_cost_elements_code"),
    )
    op.create_index("ix_cost_elements_type_active", "cost_elements", ["element_type", "is_active"])

    op.create_table(
        "production_costs",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("production_order_id", sa.String(length=36), sa.ForeignKey("production_orders.id"), nullable=False),
        sa.Column("cost_center_id", sa.String(length=36), sa.ForeignKey("cost_centers.id"), nullable=False),
        sa.Column("cost_element_id", sa.String(length=36), sa.ForeignKey("cost_elements.id"), nullable=False),
        sa.Column(
            "journal_entry_line_id",
            sa.String(length=36),
            sa.ForeignKey("journal_entry_lines.id"),
            nullable=True,
        ),
        sa.Column("amount", sa.Float(), nullable=False),
        sa.Column("cost_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("row_version", sa.BigInteger(), nullable=False, server_default="1"),
    )
    op.create_index("ix_production_costs_order_date", "production_costs", ["production_order_id", "cost_date"])

    op.create_table(
        "product_cost_snapshots",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("product_id", sa.String(length=36), sa.ForeignKey("products.id"), nullable=False),
        sa.Column(
            "production_order_id",
            sa.String(length=36),
            sa.ForeignKey("production_orders.id"),
            nullable=True,
        ),
        sa.Column("snapshot_date", sa.DateTime(timezone=True), nullable=False),
        sa.Column("quantity_basis", sa.Float(), nullable=False),
        sa.Column("material_cost", sa.Float(), nullable=False, server_default="0"),
        sa.Column("labor_cost", sa.Float(), nullable=False, server_default="0"),
        sa.Column("overhead_cost", sa.Float(), nullable=False, server_default="0"),
        sa.Column("waste_cost", sa.Float(), nullable=False, server_default="0"),
        sa.Column("total_cost", sa.Float(), nullable=False, server_default="0"),
        sa.Column("cost_per_unit", sa.Float(), nullable=False, server_default="0"),
        sa.Column("costing_method", sa.String(length=30), nullable=False, server_default="ACTUAL"),
        sa.Column("version_no", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.CheckConstraint("quantity_basis > 0", name="ck_product_cost_snapshots_qty_positive"),
    )
    op.create_index(
        "ix_product_cost_snapshots_product_date",
        "product_cost_snapshots",
        ["product_id", "snapshot_date"],
    )


def downgrade() -> None:
    op.drop_index("ix_product_cost_snapshots_product_date", table_name="product_cost_snapshots")
    op.drop_table("product_cost_snapshots")
    op.drop_index("ix_production_costs_order_date", table_name="production_costs")
    op.drop_table("production_costs")
    op.drop_index("ix_cost_elements_type_active", table_name="cost_elements")
    op.drop_table("cost_elements")
    op.drop_index("ix_cost_centers_type_active", table_name="cost_centers")
    op.drop_table("cost_centers")
    op.drop_index("ix_qc_inspections_order_decision", table_name="qc_inspections")
    op.drop_table("qc_inspections")
    op.drop_table("production_receipt_items")
    op.drop_index("ix_production_receipts_branch_status", table_name="production_receipts")
    op.drop_table("production_receipts")
    op.drop_table("material_issue_items")
    op.drop_index("ix_material_issues_branch_status", table_name="material_issues")
    op.drop_table("material_issues")
    op.drop_index("ix_production_orders_branch_status", table_name="production_orders")
    op.drop_table("production_orders")

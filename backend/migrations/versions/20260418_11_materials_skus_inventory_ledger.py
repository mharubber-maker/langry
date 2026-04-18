"""materials/skus split + stock items + inventory ledger + balances

Revision ID: 20260418_11
Revises: 20260418_10
Create Date: 2026-04-18
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260418_11"
down_revision: str | None = "20260418_10"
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
    # ---------- materials (الخامات) ----------
    op.create_table(
        "materials",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=True),
        sa.Column("category_id", sa.String(length=36), nullable=False),
        sa.Column("base_uom_id", sa.String(length=36), nullable=False),
        sa.Column("material_code", sa.String(length=50), nullable=False),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("name_ar", sa.String(length=200), nullable=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("color", sa.String(length=50), nullable=True),
        sa.Column("spec", sa.JSON(), nullable=True),
        sa.Column("is_stock_item", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("is_purchasable", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("is_consumable", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("standard_cost", sa.Numeric(18, 6), nullable=True),
        sa.Column("min_qty", sa.Numeric(18, 4), nullable=True),
        sa.Column("max_qty", sa.Numeric(18, 4), nullable=True),
        sa.Column("reorder_point", sa.Numeric(18, 4), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_materials_brand_id_brands"),
        sa.ForeignKeyConstraint(["category_id"], ["material_categories.id"], name="fk_materials_category_id_material_categories"),
        sa.ForeignKeyConstraint(["base_uom_id"], ["units_of_measure.id"], name="fk_materials_base_uom_id_units_of_measure"),
        sa.UniqueConstraint("brand_id", "material_code", name="uq_materials_brand_code"),
    )
    op.create_index("ix_materials_category_active", "materials", ["category_id", "is_active"])
    op.create_index("ix_materials_brand_active", "materials", ["brand_id", "is_active"])

    # ---------- material_uom_conversions (تحويلات خاصة بمادة) ----------
    op.create_table(
        "material_uom_conversions",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("material_id", sa.String(length=36), nullable=False),
        sa.Column("from_uom_id", sa.String(length=36), nullable=False),
        sa.Column("to_uom_id", sa.String(length=36), nullable=False),
        sa.Column("multiplier", sa.Numeric(18, 8), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["material_id"], ["materials.id"], name="fk_material_uom_conversions_material_id_materials"),
        sa.ForeignKeyConstraint(["from_uom_id"], ["units_of_measure.id"], name="fk_material_uom_conversions_from_uom_id_units_of_measure"),
        sa.ForeignKeyConstraint(["to_uom_id"], ["units_of_measure.id"], name="fk_material_uom_conversions_to_uom_id_units_of_measure"),
        sa.UniqueConstraint("material_id", "from_uom_id", "to_uom_id", name="uq_material_uom_conversions_triple"),
        sa.CheckConstraint("from_uom_id <> to_uom_id", name="ck_material_uom_conversions_different"),
        sa.CheckConstraint("multiplier > 0", name="ck_material_uom_conversions_multiplier_positive"),
    )

    # ---------- product_models (الموديلات) ----------
    op.create_table(
        "product_models",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=False),
        sa.Column("model_code", sa.String(length=50), nullable=False),
        sa.Column("model_name", sa.String(length=200), nullable=False),
        sa.Column("model_name_ar", sa.String(length=200), nullable=True),
        sa.Column("product_type", sa.String(length=30), nullable=False, server_default="FINISHED_GOOD"),
        sa.Column("season", sa.String(length=30), nullable=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("base_uom_id", sa.String(length=36), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_product_models_brand_id_brands"),
        sa.ForeignKeyConstraint(["base_uom_id"], ["units_of_measure.id"], name="fk_product_models_base_uom_id_units_of_measure"),
        sa.UniqueConstraint("brand_id", "model_code", name="uq_product_models_brand_code"),
    )

    # ---------- skus (الوحدة الفعلية للبيع: موديل + لون + مقاس) ----------
    op.create_table(
        "skus",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=False),
        sa.Column("model_id", sa.String(length=36), nullable=False),
        sa.Column("color_id", sa.String(length=36), nullable=True),
        sa.Column("size_id", sa.String(length=36), nullable=True),
        sa.Column("sku_code", sa.String(length=50), nullable=False),
        sa.Column("barcode", sa.String(length=100), nullable=True),
        sa.Column("status", sa.String(length=30), nullable=False, server_default="ACTIVE"),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_skus_brand_id_brands"),
        sa.ForeignKeyConstraint(["model_id"], ["product_models.id"], name="fk_skus_model_id_product_models"),
        sa.ForeignKeyConstraint(["color_id"], ["colors.id"], name="fk_skus_color_id_colors"),
        sa.ForeignKeyConstraint(["size_id"], ["sizes.id"], name="fk_skus_size_id_sizes"),
        sa.UniqueConstraint("brand_id", "sku_code", name="uq_skus_brand_code"),
        sa.UniqueConstraint("brand_id", "model_id", "color_id", "size_id", name="uq_skus_variant"),
    )
    op.create_index("ix_skus_barcode", "skus", ["barcode"])
    op.create_index("ix_skus_model", "skus", ["model_id", "status"])

    # ---------- stock_items (طبقة التوحيد بين Material و SKU) ----------
    op.create_table(
        "stock_items",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("item_kind", sa.String(length=20), nullable=False),  # MATERIAL or SKU
        sa.Column("material_id", sa.String(length=36), nullable=True),
        sa.Column("sku_id", sa.String(length=36), nullable=True),
        sa.Column("base_uom_id", sa.String(length=36), nullable=False),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["material_id"], ["materials.id"], name="fk_stock_items_material_id_materials"),
        sa.ForeignKeyConstraint(["sku_id"], ["skus.id"], name="fk_stock_items_sku_id_skus"),
        sa.ForeignKeyConstraint(["base_uom_id"], ["units_of_measure.id"], name="fk_stock_items_base_uom_id_units_of_measure"),
        sa.CheckConstraint("item_kind in ('MATERIAL','SKU')", name="ck_stock_items_kind"),
        sa.CheckConstraint(
            "(item_kind = 'MATERIAL' and material_id is not null and sku_id is null) or "
            "(item_kind = 'SKU' and sku_id is not null and material_id is null)",
            name="ck_stock_items_kind_xor",
        ),
        sa.UniqueConstraint("material_id", name="uq_stock_items_material"),
        sa.UniqueConstraint("sku_id", name="uq_stock_items_sku"),
    )

    # ---------- inventory_txns (دفتر حركة المخزون - append-only) ----------
    op.create_table(
        "inventory_txns",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=False),
        sa.Column("warehouse_id", sa.String(length=36), nullable=False),
        sa.Column("stock_item_id", sa.String(length=36), nullable=False),
        sa.Column("inventory_txn_type_id", sa.String(length=36), nullable=True),
        sa.Column("parent_txn_id", sa.String(length=36), nullable=True),
        sa.Column("reversal_of_txn_id", sa.String(length=36), nullable=True),

        sa.Column("txn_no", sa.String(length=50), nullable=False),
        sa.Column("txn_date", sa.Date(), nullable=False),
        sa.Column("txn_type", sa.String(length=30), nullable=False),
        sa.Column("direction", sa.String(length=3), nullable=False),  # IN, OUT
        sa.Column("qty", sa.Numeric(18, 4), nullable=False),
        sa.Column("uom_id", sa.String(length=36), nullable=False),
        sa.Column("unit_cost", sa.Numeric(18, 6), nullable=True),
        sa.Column("total_cost", sa.Numeric(18, 4), nullable=True),

        sa.Column("reference_type", sa.String(length=50), nullable=True),
        sa.Column("reference_id", sa.String(length=36), nullable=True),
        sa.Column("lot_no", sa.String(length=100), nullable=True),
        sa.Column("posted", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("posted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),

        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("created_by", sa.String(length=36), nullable=True),
        sa.Column("updated_by", sa.String(length=36), nullable=True),
        # ملاحظة: لا soft-delete في الدفتر — الإلغاء عبر reversal_of_txn_id

        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_inventory_txns_brand_id_brands"),
        sa.ForeignKeyConstraint(["warehouse_id"], ["warehouses.id"], name="fk_inventory_txns_warehouse_id_warehouses"),
        sa.ForeignKeyConstraint(["stock_item_id"], ["stock_items.id"], name="fk_inventory_txns_stock_item_id_stock_items"),
        sa.ForeignKeyConstraint(["inventory_txn_type_id"], ["inventory_txn_types.id"], name="fk_inventory_txns_inventory_txn_type_id_inventory_txn_types"),
        sa.ForeignKeyConstraint(["parent_txn_id"], ["inventory_txns.id"], name="fk_inventory_txns_parent_txn_id_inventory_txns"),
        sa.ForeignKeyConstraint(["reversal_of_txn_id"], ["inventory_txns.id"], name="fk_inventory_txns_reversal_of_txn_id_inventory_txns"),
        sa.ForeignKeyConstraint(["uom_id"], ["units_of_measure.id"], name="fk_inventory_txns_uom_id_units_of_measure"),

        sa.UniqueConstraint("brand_id", "txn_no", name="uq_inventory_txns_brand_txn_no"),
        sa.CheckConstraint("direction in ('IN','OUT')", name="ck_inventory_txns_direction"),
        sa.CheckConstraint("qty > 0", name="ck_inventory_txns_qty_positive"),
    )
    op.create_index("ix_inventory_txns_lookup", "inventory_txns", ["brand_id", "warehouse_id", "stock_item_id", "txn_date"])
    op.create_index("ix_inventory_txns_reference", "inventory_txns", ["reference_type", "reference_id"])

    # ---------- inventory_balances (الأرصدة المحسوبة) ----------
    op.create_table(
        "inventory_balances",
        sa.Column("brand_id", sa.String(length=36), nullable=False),
        sa.Column("warehouse_id", sa.String(length=36), nullable=False),
        sa.Column("stock_item_id", sa.String(length=36), nullable=False),
        sa.Column("qty_on_hand", sa.Numeric(18, 4), nullable=False, server_default="0"),
        sa.Column("qty_reserved", sa.Numeric(18, 4), nullable=False, server_default="0"),
        sa.Column("qty_available", sa.Numeric(18, 4), nullable=False, server_default="0"),
        sa.Column("avg_cost", sa.Numeric(18, 6), nullable=False, server_default="0"),
        sa.Column("last_txn_id", sa.String(length=36), nullable=True),
        sa.Column("last_txn_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.PrimaryKeyConstraint("brand_id", "warehouse_id", "stock_item_id", name="pk_inventory_balances"),
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_inventory_balances_brand_id_brands"),
        sa.ForeignKeyConstraint(["warehouse_id"], ["warehouses.id"], name="fk_inventory_balances_warehouse_id_warehouses"),
        sa.ForeignKeyConstraint(["stock_item_id"], ["stock_items.id"], name="fk_inventory_balances_stock_item_id_stock_items"),
    )
    op.create_index("ix_inventory_balances_stock_item", "inventory_balances", ["stock_item_id"])

    # ---------- stock_reorder_rules ----------
    op.create_table(
        "stock_reorder_rules",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=False),
        sa.Column("warehouse_id", sa.String(length=36), nullable=False),
        sa.Column("stock_item_id", sa.String(length=36), nullable=False),
        sa.Column("min_qty", sa.Numeric(18, 4), nullable=False, server_default="0"),
        sa.Column("max_qty", sa.Numeric(18, 4), nullable=True),
        sa.Column("reorder_point", sa.Numeric(18, 4), nullable=False),
        sa.Column("reorder_qty", sa.Numeric(18, 4), nullable=False),
        sa.Column("lead_time_days", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_stock_reorder_rules_brand_id_brands"),
        sa.ForeignKeyConstraint(["warehouse_id"], ["warehouses.id"], name="fk_stock_reorder_rules_warehouse_id_warehouses"),
        sa.ForeignKeyConstraint(["stock_item_id"], ["stock_items.id"], name="fk_stock_reorder_rules_stock_item_id_stock_items"),
        sa.UniqueConstraint("brand_id", "warehouse_id", "stock_item_id", name="uq_stock_reorder_rules_scope"),
    )

    # ---------- inventory_lots (الباتشات والرولات) ----------
    op.create_table(
        "inventory_lots",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=False),
        sa.Column("stock_item_id", sa.String(length=36), nullable=False),
        sa.Column("lot_no", sa.String(length=100), nullable=False),
        sa.Column("origin_type", sa.String(length=30), nullable=True),  # PURCHASE, PRODUCTION, OPENING
        sa.Column("origin_reference_type", sa.String(length=50), nullable=True),
        sa.Column("origin_reference_id", sa.String(length=36), nullable=True),
        sa.Column("manufacture_date", sa.Date(), nullable=True),
        sa.Column("expiry_date", sa.Date(), nullable=True),
        sa.Column("supplier_id", sa.String(length=36), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_inventory_lots_brand_id_brands"),
        sa.ForeignKeyConstraint(["stock_item_id"], ["stock_items.id"], name="fk_inventory_lots_stock_item_id_stock_items"),
        sa.ForeignKeyConstraint(["supplier_id"], ["suppliers.id"], name="fk_inventory_lots_supplier_id_suppliers"),
        sa.UniqueConstraint("brand_id", "stock_item_id", "lot_no", name="uq_inventory_lots_scope_lot"),
    )

    # ---------- warehouse_zones + bins (تموقع داخل المخزن) ----------
    op.create_table(
        "warehouse_zones",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("warehouse_id", sa.String(length=36), nullable=False),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["warehouse_id"], ["warehouses.id"], name="fk_warehouse_zones_warehouse_id_warehouses"),
        sa.UniqueConstraint("warehouse_id", "code", name="uq_warehouse_zones_warehouse_code"),
    )

    op.create_table(
        "warehouse_bins",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("warehouse_id", sa.String(length=36), nullable=False),
        sa.Column("zone_id", sa.String(length=36), nullable=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["warehouse_id"], ["warehouses.id"], name="fk_warehouse_bins_warehouse_id_warehouses"),
        sa.ForeignKeyConstraint(["zone_id"], ["warehouse_zones.id"], name="fk_warehouse_bins_zone_id_warehouse_zones"),
        sa.UniqueConstraint("warehouse_id", "code", name="uq_warehouse_bins_warehouse_code"),
    )


def downgrade() -> None:
    op.drop_table("warehouse_bins")
    op.drop_table("warehouse_zones")
    op.drop_table("inventory_lots")
    op.drop_table("stock_reorder_rules")
    op.drop_table("inventory_balances")
    op.drop_table("inventory_txns")
    op.drop_table("stock_items")
    op.drop_table("skus")
    op.drop_table("product_models")
    op.drop_table("material_uom_conversions")
    op.drop_table("materials")

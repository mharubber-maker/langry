"""master data foundation: currencies, taxes, uom, payment methods, treasuries,
material categories, colors, sizes, geographic data

Revision ID: 20260418_10
Revises: 20260418_09
Create Date: 2026-04-18
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260418_10"
down_revision: str | None = "20260418_09"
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
    # ---------- currencies ----------
    op.create_table(
        "currencies",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=3), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("symbol", sa.String(length=10), nullable=True),
        sa.Column("decimal_places", sa.Integer(), nullable=False, server_default="2"),
        sa.Column("is_base", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.UniqueConstraint("code", name="uq_currencies_code"),
    )

    # ---------- exchange_rates ----------
    op.create_table(
        "exchange_rates",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("from_currency_code", sa.String(length=3), nullable=False),
        sa.Column("to_currency_code", sa.String(length=3), nullable=False),
        sa.Column("rate", sa.Numeric(18, 8), nullable=False),
        sa.Column("effective_date", sa.Date(), nullable=False),
        sa.Column("source", sa.String(length=50), nullable=True),
        *_AUDIT_COLS,
        sa.UniqueConstraint("from_currency_code", "to_currency_code", "effective_date", name="uq_exchange_rates_pair_date"),
        sa.CheckConstraint("rate > 0", name="ck_exchange_rates_rate_positive"),
    )
    op.create_index("ix_exchange_rates_lookup", "exchange_rates", ["from_currency_code", "to_currency_code", "effective_date"])

    # ---------- units_of_measure ----------
    op.create_table(
        "units_of_measure",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=20), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("category", sa.String(length=30), nullable=False),  # COUNT, LENGTH, WEIGHT, AREA, VOLUME
        sa.Column("is_base", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.UniqueConstraint("code", name="uq_units_of_measure_code"),
        sa.CheckConstraint("category in ('COUNT','LENGTH','WEIGHT','AREA','VOLUME','TIME','OTHER')", name="ck_units_of_measure_category"),
    )

    # ---------- uom_conversions (تحويلات عامة) ----------
    op.create_table(
        "uom_conversions",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("from_uom_id", sa.String(length=36), nullable=False),
        sa.Column("to_uom_id", sa.String(length=36), nullable=False),
        sa.Column("multiplier", sa.Numeric(18, 8), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["from_uom_id"], ["units_of_measure.id"], name="fk_uom_conversions_from_uom_id_units_of_measure"),
        sa.ForeignKeyConstraint(["to_uom_id"], ["units_of_measure.id"], name="fk_uom_conversions_to_uom_id_units_of_measure"),
        sa.UniqueConstraint("from_uom_id", "to_uom_id", name="uq_uom_conversions_pair"),
        sa.CheckConstraint("from_uom_id <> to_uom_id", name="ck_uom_conversions_different"),
        sa.CheckConstraint("multiplier > 0", name="ck_uom_conversions_multiplier_positive"),
    )

    # ---------- tax_codes ----------
    op.create_table(
        "tax_codes",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("rate_percent", sa.Numeric(7, 4), nullable=False),
        sa.Column("is_recoverable", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("effective_from", sa.Date(), nullable=True),
        sa.Column("effective_to", sa.Date(), nullable=True),
        *_AUDIT_COLS,
        sa.UniqueConstraint("code", name="uq_tax_codes_code"),
        sa.CheckConstraint("rate_percent >= 0 and rate_percent <= 100", name="ck_tax_codes_rate_range"),
    )

    # ---------- payment_methods ----------
    op.create_table(
        "payment_methods",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("method_type", sa.String(length=30), nullable=False),  # CASH, BANK, WALLET, COD
        sa.Column("requires_treasury", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.UniqueConstraint("code", name="uq_payment_methods_code"),
        sa.CheckConstraint("method_type in ('CASH','BANK','WALLET','COD','CHEQUE','OTHER')", name="ck_payment_methods_type"),
    )

    # ---------- payment_method_fees ----------
    op.create_table(
        "payment_method_fees",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("payment_method_id", sa.String(length=36), nullable=False),
        sa.Column("fee_type", sa.String(length=20), nullable=False),  # PERCENT, AMOUNT
        sa.Column("fee_value", sa.Numeric(18, 4), nullable=False),
        sa.Column("min_fee", sa.Numeric(18, 4), nullable=True),
        sa.Column("max_fee", sa.Numeric(18, 4), nullable=True),
        sa.Column("effective_from", sa.Date(), nullable=False),
        sa.Column("effective_to", sa.Date(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["payment_method_id"], ["payment_methods.id"], name="fk_payment_method_fees_payment_method_id_payment_methods"),
        sa.CheckConstraint("fee_type in ('PERCENT','AMOUNT')", name="ck_payment_method_fees_type"),
        sa.CheckConstraint("fee_value >= 0", name="ck_payment_method_fees_value_nonneg"),
    )

    # ---------- treasuries ----------
    op.create_table(
        "treasuries",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=True),
        sa.Column("branch_id", sa.String(length=36), nullable=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("name_ar", sa.String(length=150), nullable=True),
        sa.Column("treasury_type", sa.String(length=30), nullable=False, server_default="CASH"),
        sa.Column("currency_code", sa.String(length=3), nullable=False, server_default="EGP"),
        sa.Column("opening_balance", sa.Numeric(18, 4), nullable=False, server_default="0"),
        sa.Column("current_balance", sa.Numeric(18, 4), nullable=False, server_default="0"),
        sa.Column("custodian_user_id", sa.String(length=36), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_treasuries_brand_id_brands"),
        sa.ForeignKeyConstraint(["branch_id"], ["branches.id"], name="fk_treasuries_branch_id_branches"),
        sa.UniqueConstraint("brand_id", "code", name="uq_treasuries_brand_code"),
        sa.CheckConstraint("treasury_type in ('CASH','BANK','PETTY_CASH','WALLET','SAFE')", name="ck_treasuries_type"),
    )

    # ---------- material_categories ----------
    op.create_table(
        "material_categories",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("parent_category_id", sa.String(length=36), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["parent_category_id"], ["material_categories.id"], name="fk_material_categories_parent_category_id_material_categories"),
        sa.UniqueConstraint("code", name="uq_material_categories_code"),
    )

    # ---------- colors ----------
    op.create_table(
        "colors",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("hex_code", sa.String(length=7), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.UniqueConstraint("code", name="uq_colors_code"),
    )

    # ---------- sizes ----------
    op.create_table(
        "sizes",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=20), nullable=False),
        sa.Column("name", sa.String(length=50), nullable=False),
        sa.Column("size_group", sa.String(length=30), nullable=True),  # WOMEN, MEN, KIDS, NUMERIC
        sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.UniqueConstraint("code", name="uq_sizes_code"),
    )

    # ---------- countries ----------
    op.create_table(
        "countries",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("iso2", sa.String(length=2), nullable=False),
        sa.Column("iso3", sa.String(length=3), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("currency_code", sa.String(length=3), nullable=True),
        sa.Column("phone_code", sa.String(length=10), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.UniqueConstraint("iso2", name="uq_countries_iso2"),
        sa.UniqueConstraint("iso3", name="uq_countries_iso3"),
    )

    # ---------- governorates ----------
    op.create_table(
        "governorates",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("country_id", sa.String(length=36), nullable=False),
        sa.Column("code", sa.String(length=20), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["country_id"], ["countries.id"], name="fk_governorates_country_id_countries"),
        sa.UniqueConstraint("country_id", "code", name="uq_governorates_country_code"),
    )

    # ---------- cities ----------
    op.create_table(
        "cities",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("governorate_id", sa.String(length=36), nullable=False),
        sa.Column("code", sa.String(length=20), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["governorate_id"], ["governorates.id"], name="fk_cities_governorate_id_governorates"),
        sa.UniqueConstraint("governorate_id", "code", name="uq_cities_governorate_code"),
    )

    # ---------- payment_terms ----------
    op.create_table(
        "payment_terms",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("net_days", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("discount_percent", sa.Numeric(7, 4), nullable=False, server_default="0"),
        sa.Column("discount_days", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.UniqueConstraint("code", name="uq_payment_terms_code"),
    )

    # ---------- departments ----------
    op.create_table(
        "departments",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("brand_id", sa.String(length=36), nullable=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("parent_department_id", sa.String(length=36), nullable=True),
        sa.Column("manager_user_id", sa.String(length=36), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["parent_department_id"], ["departments.id"], name="fk_departments_parent_department_id_departments"),
        sa.UniqueConstraint("brand_id", "code", name="uq_departments_brand_code"),
    )


def downgrade() -> None:
    op.drop_table("departments")
    op.drop_table("payment_terms")
    op.drop_table("cities")
    op.drop_table("governorates")
    op.drop_table("countries")
    op.drop_table("sizes")
    op.drop_table("colors")
    op.drop_table("material_categories")
    op.drop_table("treasuries")
    op.drop_table("payment_method_fees")
    op.drop_table("payment_methods")
    op.drop_table("tax_codes")
    op.drop_table("uom_conversions")
    op.drop_table("units_of_measure")
    op.drop_table("exchange_rates")
    op.drop_table("currencies")

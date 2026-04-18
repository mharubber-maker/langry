"""multi-brand foundation + identity (users, roles, permissions)

Revision ID: 20260418_09
Revises: 20260417_08
Create Date: 2026-04-18
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20260418_09"
down_revision: str | None = "20260417_08"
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
    # ---------- companies ----------
    op.create_table(
        "companies",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("legal_name", sa.String(length=250), nullable=True),
        sa.Column("base_currency_code", sa.String(length=3), nullable=False, server_default="EGP"),
        sa.Column("tax_no", sa.String(length=50), nullable=True),
        sa.Column("commercial_register", sa.String(length=50), nullable=True),
        sa.Column("phone", sa.String(length=30), nullable=True),
        sa.Column("address", sa.Text(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.UniqueConstraint("code", name="uq_companies_code"),
    )

    # ---------- brands ----------
    op.create_table(
        "brands",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("company_id", sa.String(length=36), nullable=False),
        sa.Column("code", sa.String(length=30), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("name_ar", sa.String(length=150), nullable=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["company_id"], ["companies.id"], name="fk_brands_company_id_companies"),
        sa.UniqueConstraint("company_id", "code", name="uq_brands_company_code"),
    )
    op.create_index("ix_brands_company_active", "brands", ["company_id", "is_active"])

    # ---------- users ----------
    op.create_table(
        "users",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("email", sa.String(length=200), nullable=False),
        sa.Column("username", sa.String(length=100), nullable=False),
        sa.Column("full_name", sa.String(length=200), nullable=False),
        sa.Column("phone", sa.String(length=30), nullable=True),
        sa.Column("password_hash", sa.String(length=255), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("is_superuser", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("last_login_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("password_changed_at", sa.DateTime(timezone=True), nullable=True),
        *_AUDIT_COLS,
        sa.UniqueConstraint("email", name="uq_users_email"),
        sa.UniqueConstraint("username", name="uq_users_username"),
    )
    op.create_index("ix_users_active", "users", ["is_active"])

    # ---------- roles ----------
    op.create_table(
        "roles",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=50), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("name_ar", sa.String(length=100), nullable=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("is_system", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.UniqueConstraint("code", name="uq_roles_code"),
    )

    # ---------- permissions ----------
    op.create_table(
        "permissions",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("code", sa.String(length=100), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("module", sa.String(length=50), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        *_AUDIT_COLS,
        sa.UniqueConstraint("code", name="uq_permissions_code"),
    )
    op.create_index("ix_permissions_module", "permissions", ["module"])

    # ---------- role_permissions ----------
    op.create_table(
        "role_permissions",
        sa.Column("role_id", sa.String(length=36), nullable=False),
        sa.Column("permission_id", sa.String(length=36), nullable=False),
        sa.Column("granted_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("granted_by", sa.String(length=36), nullable=True),
        sa.PrimaryKeyConstraint("role_id", "permission_id", name="pk_role_permissions"),
        sa.ForeignKeyConstraint(["role_id"], ["roles.id"], name="fk_role_permissions_role_id_roles", ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["permission_id"], ["permissions.id"], name="fk_role_permissions_permission_id_permissions", ondelete="CASCADE"),
    )

    # ---------- user_brand_roles ----------
    op.create_table(
        "user_brand_roles",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("user_id", sa.String(length=36), nullable=False),
        sa.Column("brand_id", sa.String(length=36), nullable=True),  # NULL = جميع الماركات
        sa.Column("role_id", sa.String(length=36), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        *_AUDIT_COLS,
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], name="fk_user_brand_roles_user_id_users", ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["brand_id"], ["brands.id"], name="fk_user_brand_roles_brand_id_brands"),
        sa.ForeignKeyConstraint(["role_id"], ["roles.id"], name="fk_user_brand_roles_role_id_roles"),
        sa.UniqueConstraint("user_id", "brand_id", "role_id", name="uq_user_brand_roles_assignment"),
    )
    op.create_index("ix_user_brand_roles_user", "user_brand_roles", ["user_id", "is_active"])

    # ---------- user_sessions (للـ JWT/Token tracking) ----------
    op.create_table(
        "user_sessions",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("user_id", sa.String(length=36), nullable=False),
        sa.Column("token_hash", sa.String(length=255), nullable=False),
        sa.Column("issued_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("revoked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("ip_address", sa.String(length=64), nullable=True),
        sa.Column("user_agent", sa.String(length=500), nullable=True),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], name="fk_user_sessions_user_id_users", ondelete="CASCADE"),
        sa.UniqueConstraint("token_hash", name="uq_user_sessions_token_hash"),
    )
    op.create_index("ix_user_sessions_user_active", "user_sessions", ["user_id", "expires_at"])

    # ---------- إضافة brand_id للجداول الموجودة (nullable للسماح بالـ migration) ----------
    for table_name in (
        "branches",
        "products",
        "warehouses",
        "customers",
        "suppliers",
        "sales_orders",
        "sales_invoices",
        "purchase_requests",
        "purchase_orders",
        "purchase_receipts",
        "production_orders",
        "production_receipts",
        "material_issues",
        "supplier_quotations",
        "request_for_quotations",
    ):
        with op.batch_alter_table(table_name) as batch_op:
            batch_op.add_column(sa.Column("brand_id", sa.String(length=36), nullable=True))


def downgrade() -> None:
    for table_name in (
        "branches",
        "products",
        "warehouses",
        "customers",
        "suppliers",
        "sales_orders",
        "sales_invoices",
        "purchase_requests",
        "purchase_orders",
        "purchase_receipts",
        "production_orders",
        "production_receipts",
        "material_issues",
        "supplier_quotations",
        "request_for_quotations",
    ):
        with op.batch_alter_table(table_name) as batch_op:
            batch_op.drop_column("brand_id")

    op.drop_table("user_sessions")
    op.drop_table("user_brand_roles")
    op.drop_table("role_permissions")
    op.drop_table("permissions")
    op.drop_table("roles")
    op.drop_table("users")
    op.drop_table("brands")
    op.drop_table("companies")

import unittest
from types import SimpleNamespace

from app.core.security import build_user_context
from app.modules.posting_profiles.domain.entities import DocumentAccountingProfile


class SecurityAndPostingRuntimeTests(unittest.TestCase):
    def test_development_fallback_builds_admin_context(self) -> None:
        settings = SimpleNamespace(app_env="development", allow_insecure_dev_auth=True)
        user = build_user_context(settings, user_id=None, roles_header=None, branch_id="B-1")

        self.assertEqual(user.user_id, "dev-admin")
        self.assertTrue(user.has_permission("system:*"))
        self.assertEqual(user.branch_id, "B-1")

    def test_production_requires_user_id(self) -> None:
        settings = SimpleNamespace(app_env="production", allow_insecure_dev_auth=False)

        with self.assertRaises(ValueError):
            build_user_context(settings, user_id=None, roles_header=None, branch_id=None)

    def test_role_permissions_expand_correctly(self) -> None:
        settings = SimpleNamespace(app_env="production", allow_insecure_dev_auth=False)
        user = build_user_context(
            settings,
            user_id="u-1",
            roles_header="finance, sales",
            branch_id=None,
        )

        self.assertTrue(user.has_permission("posting_profiles:read"))
        self.assertTrue(user.has_permission("sales:write"))
        self.assertFalse(user.has_permission("production:write"))

    def test_development_without_insecure_flag_requires_user_id(self) -> None:
        settings = SimpleNamespace(app_env="development", allow_insecure_dev_auth=False)
        with self.assertRaises(ValueError):
            build_user_context(settings, user_id=None, roles_header=None, branch_id=None)

    def test_posting_profile_rejects_same_account(self) -> None:
        profile = DocumentAccountingProfile(
            document_type="PURCHASE_RECEIPT",
            event_code="STOCK_IN",
            debit_account_id="A-1",
            credit_account_id="A-1",
            posting_key="receipt-stock",
        )

        with self.assertRaises(Exception):
            profile.validate()


if __name__ == "__main__":
    unittest.main()

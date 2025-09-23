from odoo.addons.impersonate_login.tests.test_impersonate_login import TestImpersonateLogin


class TestImpersonateLogin(TestImpersonateLogin):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()

    def test_001_action_impersonate_login_domain_and_context(self):
        """Ensure custom domain and context are enforced based on allowed types"""
        # Login as admin (current user is the one whose allowed types matter)
        self.authenticate(user="admin", password="admin")
        self.assertEqual(self.session.uid, self.admin_user.id)

        # Case 1: none -> domain restricts to no users
        self.admin_user.write({"xx_allowed_user_types": "none"})
        data = self._action_impersonate_login()
        result = data["result"]
        self.assertIn("domain", result)
        self.assertEqual(result["domain"], [["id", "=", -1]])
        self.assertIn("context", result)
        self.assertEqual(result["context"].get("create"), False)

        # Case 2: all -> domain excludes self only
        self.admin_user.write({"xx_allowed_user_types": "all"})
        data = self._action_impersonate_login()
        result = data["result"]
        self.assertEqual(result["domain"], [["id", "!=", self.admin_user.id]])
        self.assertEqual(result["context"].get("create"), False)

        # Case 3: portal -> domain excludes self and targets portal users
        self.admin_user.write({"xx_allowed_user_types": "portal"})
        data = self._action_impersonate_login()
        result = data["result"]
        self.assertEqual(
            result["domain"],
            [["id", "!=", self.admin_user.id], ["xx_is_portal_user", "=", True]],
        )
        self.assertEqual(result["context"].get("create"), False)

    def test_002_banner_and_back_to_origin_route(self):
        """When impersonating, banner and exit link render; route returns to origin"""
        # Login as admin and impersonate demo
        self.authenticate(user="admin", password="admin")
        # Ensure admin is allowed to impersonate after returning to origin
        self.admin_user.write({"xx_allowed_user_types": "all"})
        self._impersonate_user(self.demo_user)

        # Ensure homepage renders banner while impersonating
        resp = self.url_open("/")
        self.assertEqual(resp.status_code, 200)
        html = resp.text
        self.assertIn('id="impersonate_banner_wrapper"', html)
        self.assertIn('id="o_impersonate_logout"', html)

        # Call back_to_origin route
        resp = self.url_open("/impersonate/back_to_origin_login")
        # Accept either a 3xx redirect to /web or a 200 OK if redirects are auto-followed
        if resp.status_code in (301, 302, 303, 307, 308):
            self.assertTrue(resp.headers.get("Location", "").endswith("/web"))
        else:
            self.assertEqual(resp.status_code, 200)

        # Verify we're back to admin and no longer impersonating
        data = self._get_session_info()
        result = data["result"]
        self.assertEqual(result["username"], self.admin_user.login)
        self.assertTrue(result["is_impersonate_user"])  # admin can impersonate
        self.assertFalse(result["impersonate_from_uid"])

    def test_003_is_impersonate_user_override(self):
        """xx_allowed_user_types = 'none' disables impersonation capability"""
        # Login as admin
        self.authenticate(user="admin", password="admin")
        self.assertEqual(self.session.uid, self.admin_user.id)

        # With 'all' (default), admin has impersonation capability
        self.admin_user.write({"xx_allowed_user_types": "all"})
        data = self._get_session_info()
        result = data["result"]
        self.assertTrue(result["is_impersonate_user"])

        # With 'none', capability must be disabled
        self.admin_user.write({"xx_allowed_user_types": "none"})
        data = self._get_session_info()
        result = data["result"]
        self.assertFalse(result["is_impersonate_user"])

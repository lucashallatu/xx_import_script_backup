import base64

from odoo.tests.common import HttpCase


class TestPortalAdministration(HttpCase):
    def test_001_portal_administration_tour(self):
        # Create a demo portal user
        portal_group = self.env.ref("base.group_portal")
        user = (
            self.env["res.users"]
            .with_context(no_reset_password=True)
            .create(
                {
                    "name": "Portal Test",
                    "login": "portal.test@example.com",
                    "email": "portal.test@example.com",
                    "groups_id": [(6, 0, [portal_group.id])],
                }
            )
        )
        user.write({"password": "portal"})

        # Create a published document for that portal user
        self.env["documents.document"].sudo().create(
            {
                "name": "Test Document.pdf",
                "datas": base64.b64encode(b"Hello World"),
                "partner_id": user.partner_id.id,
                "xx_publish_in_portal": True,
            }
        )

        # Run the tour as the portal user: it will verify the tile and the document presence
        self.start_tour(
            url_path="/my", tour_name="xx_documents_portal_administration_tour", login=user.login
        )

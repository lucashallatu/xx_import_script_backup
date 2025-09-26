from odoo.tests.common import TransactionCase


class TestResPartnerSameEmail(TransactionCase):
    def setUp(self):
        super().setUp()
        self.Company = self.env["res.company"].create({"name": "TestCo"})
        self.Partner = self.env["res.partner"]

    def test_001_same_email_basic(self):
        partner_a = self.Partner.create(
            {
                "name": "Partner A",
                "email": "dup@example.com",
                "company_id": self.Company.id,
            }
        )
        partner_b = self.Partner.create(
            {
                "name": "Partner B",
                "email": "dup@example.com",
                "company_id": self.Company.id,
            }
        )
        # For partner B, the field should point to partner A (the other record with same email)
        self.assertEqual(partner_b.xx_same_email_partner_id, partner_a)

    def test_002_child_contact_ignored(self):
        parent = self.Partner.create(
            {
                "name": "Parent",
                "email": "childdup@example.com",
                "company_id": self.Company.id,
            }
        )
        child = self.Partner.create(
            {
                "name": "Child",
                "email": "childdup@example.com",
                "parent_id": parent.id,
                "company_id": self.Company.id,
            }
        )
        other = self.Partner.create(
            {
                "name": "Other",
                "email": "childdup@example.com",
                "company_id": self.Company.id,
            }
        )
        # Child contacts should not compute a duplicate pointer even if a duplicate exists
        self.assertFalse(bool(child.xx_same_email_partner_id))
        # Sanity: for the parent, a duplicate exists ("other")
        self.assertEqual(parent.xx_same_email_partner_id, other)

    def test_003_skip_empty_or_short_email(self):
        no_email = self.Partner.create(
            {
                "name": "No Email",
                "email": False,
                "company_id": self.Company.id,
            }
        )
        one_char = self.Partner.create(
            {
                "name": "One Char",
                "email": "a",
                "company_id": self.Company.id,
            }
        )
        self.assertFalse(bool(no_email.xx_same_email_partner_id))
        self.assertFalse(bool(one_char.xx_same_email_partner_id))

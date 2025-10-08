from markupsafe import Markup

from odoo.tests import HttpCase, tagged

from odoo.addons.survey.tests.common import SurveyCase


@tagged("-at_install", "post_install")
class SurveyContactGenerationTourTestCase(SurveyCase, HttpCase):
    def setUp(self):
        super().setUp()
        self.partner_portal = self.env.ref("base.partner_demo_portal")
        self.survey = self.env.ref("xx_survey_contact_generation.survey_contact_creation")
        self.initial_user_inputs = self.survey.user_input_ids

    def test_001_survey_contact_generation(self):
        # Run the survey as a portal user and get the updated contact
        self.start_tour(
            f"/survey/start/{self.survey.access_token}",
            "test_survey_contact_generation",
            login="portal",
            step_delay=500,
        )
        self.assertEqual(self.partner_portal.name, "My Name")
        self.assertEqual(self.partner_portal.email, "myname@test.com")
        self.assertEqual(self.partner_portal.comment, Markup("<p>Notes: This is a test note</p>"))
        self.assertEqual(self.partner_portal.color, 123)
        self.assertEqual(
            len(self.partner_portal.category_id.filtered(lambda x: x.name == "Prospects")), 1
        )
        self.assertTrue(
            len(self.partner_portal.category_id.filtered(lambda x: x.name == "Vendor")), 1
        )
        self.assertEqual(self.partner_portal.function, "Technical consultantServices")

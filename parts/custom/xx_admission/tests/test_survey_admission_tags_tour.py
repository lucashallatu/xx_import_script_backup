from odoo.tests import HttpCase, tagged

from odoo.addons.survey.tests.common import SurveyCase


@tagged("-at_install", "post_install")
class SurveyAdmissionTagsTourTestCase(SurveyCase, HttpCase):
    def setUp(self):
        super().setUp()
        self.partner_portal = self.env.ref("base.partner_demo_portal")
        self.survey = self.env.ref("xx_admission.survey_admission_tags")

        self.project = (
            self.env["project.project"]
            .with_context(default_xx_is_admission=True, xx_admission_mode=True)
            .create({"name": "Test Project"})
        )
        self.admission_project_management_line = self.env["xx.admission.management.line"].create(
            {
                "project_id": self.project.id,
                "survey_id": self.survey.id,
            }
        )
        self.project_task = self.env["project.task"].create(
            {
                "project_id": self.project.id,
                "partner_id": self.partner_portal.id,
            }
        )

        self.answer_token = self.project_task.xx_survey_user_input_ids[0].access_token

    def test_001_survey_admission_tags(self):
        # Run the survey as a portal user and get the updated contact
        self.start_tour(
            f"/survey/start/{self.survey.access_token}?answer_token={self.answer_token}",
            "test_survey_admission_tags",
            login="portal",
            step_delay=500,
        )
        self.assertEqual(len(self.project_task.xx_admission_tag_ids), 3)

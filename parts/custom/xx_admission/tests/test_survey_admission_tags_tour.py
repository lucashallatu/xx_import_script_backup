from odoo.tests import HttpCase, tagged

from ..tests.common import CommonAdmissionTestMixin


@tagged("-at_install", "post_install")
class SurveyAdmissionTagsTourTestCase(CommonAdmissionTestMixin, HttpCase):
    def setUp(self):
        super().setUp()
        self._setup_admissions()
        self.survey = self.env.ref("xx_admission.survey_admission_tags")

        self.answer_token = self.project_task_1.xx_survey_user_input_ids[0].access_token

    def test_001_survey_admission_tags(self):
        # Run the survey as a portal user and get the updated contact
        self.start_tour(
            f"/survey/start/{self.survey.access_token}?answer_token={self.answer_token}",
            "test_survey_admission_tags",
            login="portal",
            step_delay=500,
        )
        self.assertEqual(len(self.project_task_1.xx_admission_tag_ids), 3)

    def test_002_tags_name_create(self):
        AdmissionTag = self.env["xx.admission.tag"]
        tag_id, display_name = AdmissionTag.name_create("New Tag")
        tag = AdmissionTag.browse(tag_id)
        self.assertTrue(tag.exists())
        self.assertEqual(tag.name, "New Tag")
        self.assertEqual(display_name, tag.display_name)

        existing_tag = AdmissionTag.create({"name": "Existing Tag"})
        tag_id, display_name = AdmissionTag.name_create("Existing Tag")
        self.assertEqual(tag_id, existing_tag.id)
        self.assertEqual(display_name, existing_tag.display_name)

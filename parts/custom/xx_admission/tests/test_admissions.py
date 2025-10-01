from odoo.tests import TransactionCase, tagged

from ..tests.common import CommonAdmissionTestMixin


@tagged("post_install", "-at_install")
class AdmissionsTestCase(CommonAdmissionTestMixin, TransactionCase):
    def setUp(self):
        super().setUp()
        self._setup_admissions()

    def test_001_create_admission_project(self):
        """Test the creation of an admission project and its task types."""
        self.assertTrue(self.admission_project.xx_is_admission)
        self.assertEqual(len(self.admission_project.type_ids), len(self.task_types))

    def test_002_create_admission_project_task(self):
        """Test the creation of a task in the admission project."""
        self.assertEqual(self.project_task_1.project_id, self.admission_project)
        self.assertTrue(self.project_task_1.xx_is_admission)

        self.assertEqual(self.project_task_1.partner_id, self.partner_portal)
        self.assertEqual(self.project_task_1.name, self.partner_portal.name)
        self.assertEqual(self.project_task_1.display_name, self.partner_portal.name)

    def test_003_admission_survey(self):
        """Test that the survey is correctly linked to the task."""
        self.assertTrue("admission" in self.survey.allowed_survey_types)
        self.assertEqual(self.project_task_1.xx_survey_user_input_ids.survey_id, self.survey)
        self.assertEqual(
            self.project_task_1.xx_survey_user_input_ids.partner_id, self.partner_portal
        )

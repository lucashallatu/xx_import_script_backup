from odoo.tests import TransactionCase, tagged

from ..tests.common import CommonAdmissionTestMixin


@tagged("post_install", "-at_install")
class AdmissionsTestCase(CommonAdmissionTestMixin, TransactionCase):
    def setUp(self):
        super().setUp()
        self._setup_admissions()

        self.project_2 = self.env["project.project"].create(
            {
                "name": "Project 2",
            }
        )

        self.project_task_2 = self.env["project.task"].create(
            {
                "project_id": self.project_2.id,
                "name": "Project Task 2",
            }
        )

    def test_001_create_admission_project(self):
        """Test the creation of an admission project and its task types."""
        self.assertTrue(self.admission_project_1.xx_is_admission)
        self.assertEqual(len(self.admission_project_1.type_ids), len(self.task_types))

    def test_002_create_admission_project_task(self):
        """Test the creation of a task in the admission project."""
        self.assertEqual(self.project_task_1.project_id, self.admission_project_1)
        self.assertTrue(self.project_task_1.xx_is_admission)

        self.assertEqual(self.project_task_1.partner_id, self.partner_portal)
        self.assertEqual(self.project_task_1.name, self.partner_portal.name)
        self.assertEqual(self.project_task_1.display_name, self.partner_portal.name)

        self.project_task_1.write({"partner_id": self.partner_demo.id})
        self.assertEqual(self.project_task_1.partner_id, self.partner_demo)
        self.assertEqual(self.project_task_1.name, self.partner_demo.name)

    def test_003_admission_survey(self):
        """Test that the survey is correctly linked to the task."""
        self.assertTrue("admission" in self.survey.allowed_survey_types)
        self.assertEqual(self.project_task_1.xx_survey_user_input_ids.survey_id, self.survey)
        self.assertEqual(
            self.project_task_1.xx_survey_user_input_ids.partner_id, self.partner_portal
        )

    def test_004_action_view_tasks_admission(self):
        action = self.admission_project_1.action_view_tasks()
        self.assertEqual(
            action["xml_id"], "xx_admission.act_project_project_2_project_task_all_admission"
        )
        self.admission_project_1.xx_is_admission = False
        action = self.admission_project_1.action_view_tasks()
        self.assertEqual(action["xml_id"], "project.act_project_project_2_project_task_all")

    def test_005_access_url_admission(self):
        self.assertEqual(
            self.project_task_1.access_url, f"/my/applications/{self.project_task_1.id}"
        )
        self.assertEqual(self.project_task_2.access_url, f"/my/tasks/{self.project_task_2.id}")

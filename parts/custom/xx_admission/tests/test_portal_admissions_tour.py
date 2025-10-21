from odoo.tests import HttpCase, tagged

from ..tests.common import CommonAdmissionTestMixin


@tagged("-at_install", "post_install")
class PortalAdmissionsTourTestCase(CommonAdmissionTestMixin, HttpCase):
    def setUp(self):
        super().setUp()
        self._setup_admissions()

        # create a second admission project
        self.admission_project_2 = (
            self.env["project.project"]
            .with_context(default_xx_is_admission=True, xx_admission_mode=True)
            .create(
                {
                    "name": "Admission Project 2",
                    "description": "Description for Admission Project 2",
                }
            )
        )

        self.admission_project_management_line_2 = self.env["xx.admission.management.line"].create(
            {
                "project_id": self.admission_project_2.id,
                "survey_id": self.survey.id,
            }
        )

        self.project = self.env["project.project"].create(
            {
                "name": "Project 3",
            }
        )

    def test_001_portal_admissions_valid(self):
        self.start_tour(
            f"/my/applications?project_id={self.admission_project_2.id}",
            "test_portal_admissions_1",
            login="portal",
            step_delay=500,
        )

    def test_002_portal_admissions_invalid_project_id(self):
        self.start_tour(
            f"/my/applications?project_id={self.project.id}",
            "test_portal_admissions_2",
            login="portal",
            step_delay=500,
        )

    def test_003_portal_admissions_no_access(self):
        self.start_tour(
            f"/my/applications/{self.project_task_1.id}",
            "test_portal_admissions_3",
        )

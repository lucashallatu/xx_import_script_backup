class CommonAdmissionTestMixin:
    @classmethod
    def _setup_admissions(self):
        # Common setup logic
        self.partner_portal = self.env.ref("base.partner_demo_portal")
        self.partner_demo = self.env.ref("base.partner_demo")

        # create a project with_context so the right task_types are linked to the project
        self.admission_project_1 = (
            self.env["project.project"]
            .with_context(default_xx_is_admission=True, xx_admission_mode=True)
            .create(
                {
                    "name": "Admission Project 1",
                }
            )
        )

        # get the task types for admission
        self.task_types = self.env["project.task.type"].search([("xx_for_admission", "=", True)])

        self.survey = self.env.ref("xx_admission.survey_admission_tags")

        self.admission_project_management_line_1 = self.env["xx.admission.management.line"].create(
            {
                "project_id": self.admission_project_1.id,
                "survey_id": self.survey.id,
            }
        )

        # create a task in the admission project
        self.project_task_1 = self.env["project.task"].create(
            {
                "partner_id": self.partner_portal.id,
                "project_id": self.admission_project_1.id,
            }
        )

        self.admission_tag = self.env["xx.admission.tag"].create(
            {
                "name": "Admission Tag",
                "sequence": 1,
            }
        )

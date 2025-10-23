from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestActivityPlan(TransactionCase):
    def setUp(self):
        super().setUp()

        # Create contract types
        self.contract_type_1 = self.env["hr.contract.type"].create({"name": "Type 1"})
        self.contract_type_2 = self.env["hr.contract.type"].create({"name": "Type 2"})

        # Create employees
        self.employee_1 = self.env["hr.employee"].create(
            {
                "name": "Test Employee 1",
            }
        )

        self.employee_2 = self.env["hr.employee"].create(
            {
                "name": "Test Employee 2",
            }
        )

        # Create contracts for employees
        self.contract_1 = self.env["hr.contract"].create(
            {
                "name": "Contract 1",
                "employee_id": self.employee_1.id,
                "wage": 1000,
                "state": "open",
                "contract_type_id": self.contract_type_1.id,
            }
        )

        self.contract_2 = self.env["hr.contract"].create(
            {
                "name": "Contract 2",
                "employee_id": self.employee_2.id,
                "wage": 1000,
                "state": "open",
                "contract_type_id": self.contract_type_2.id,
            }
        )

        # Create activity plans
        self.plan_onboarding = self.env.ref("hr.onboarding_plan")
        self.plan_onboarding.xx_contract_type_ids = [(6, 0, [self.contract_type_1.id])]

        self.plan_offboarding = self.env.ref("hr.offboarding_plan")
        self.plan_offboarding.xx_contract_type_ids = [(6, 0, [self.contract_type_2.id])]

    def test_001_available_plan_employee(self):
        scheduler = (
            self.env["mail.activity.schedule"]
            .with_context(active_id=self.employee_1.id)
            .create(
                {
                    "res_model_id": self.env.ref("hr.model_hr_employee").id,
                    "res_model": "hr.employee",
                }
            )
        )

        # Plans with matching contract type should be available
        scheduler._compute_plan_available_ids()
        available_plans = scheduler.plan_available_ids
        self.assertIn(self.plan_onboarding, available_plans)
        self.assertNotIn(self.plan_offboarding, available_plans)

    def test_002_available_plan_multiple_employees(self):
        scheduler = (
            self.env["mail.activity.schedule"]
            .with_context(active_ids=[self.employee_1.id, self.employee_2.id])
            .create(
                {
                    "res_model_id": self.env.ref("hr.model_hr_employee").id,
                    "res_model": "hr.employee",
                }
            )
        )

        # Plans with matching contract types should be available
        scheduler._compute_plan_available_ids()
        available_plans = scheduler.plan_available_ids
        self.assertIn(self.plan_onboarding, available_plans)
        self.assertIn(self.plan_offboarding, available_plans)

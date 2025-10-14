from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestHrEmployee(TransactionCase):
    def setUp(self):
        super().setUp()

        # Create allocation department for testing
        self.department1 = self.env["xx.allocation.department"].create(
            {
                "name": "Research",
                "default_percentage": 0.5,
            }
        )
        self.department2 = self.env["xx.allocation.department"].create(
            {
                "name": "Teaching",
                "default_percentage": 0.5,
            }
        )

        # Create an employee
        self.employee = self.env["hr.employee"].create(
            {
                "name": "Test Employee",
                "xx_sd_worx_identifier": "EMP123",
            }
        )

        academic_tag = self.env.ref("xx_hr.employee_label_academic")
        self.employee.category_ids += academic_tag

    def test_001_location_percentage_100(self):
        self.env["xx.employee.allocation"].create(
            {
                "employee_id": self.employee.id,
                "allocation_department_id": self.department1.id,
                "percentage": 0.6,
            }
        )

        self.env["xx.employee.allocation"].create(
            {
                "employee_id": self.employee.id,
                "allocation_department_id": self.department2.id,
                "percentage": 0.4,
            }
        )

        # This should not raise an error
        self.employee._check_allocation_percentage()

    def test_002_allocation_percentage_less_than_100(self):
        self.env["xx.employee.allocation"].create(
            {
                "employee_id": self.employee.id,
                "allocation_department_id": self.department1.id,
                "percentage": 0.3,
            }
        )

        self.env["xx.employee.allocation"].create(
            {
                "employee_id": self.employee.id,
                "allocation_department_id": self.department2.id,
                "percentage": 0.4,
            }
        )

        # Total is 70%, should raise error
        with self.assertRaises(ValueError):
            self.employee._check_allocation_percentage()

    def test_003_allocation_percentage_more_than_100(self):
        self.env["xx.employee.allocation"].create(
            {
                "employee_id": self.employee.id,
                "allocation_department_id": self.department1.id,
                "percentage": 0.6,
            }
        )

        self.env["xx.employee.allocation"].create(
            {
                "employee_id": self.employee.id,
                "allocation_department_id": self.department2.id,
                "percentage": 0.5,
            }
        )

        # Total is 110%, should raise error
        with self.assertRaises(ValueError):
            self.employee._check_allocation_percentage()

    def test_004_contract_type(self):
        self.contract_type = self.env["hr.contract.type"].create({"name": "Permanent"})
        self.contract = self.env["hr.contract"].create(
            {"name": "Test Contract", "contract_type_id": self.contract_type.id, "wage": 1000}
        )
        self.employee = self.env["hr.employee"].create(
            {"name": "Test Employee", "contract_id": self.contract.id}
        )

        self.assertEqual(self.employee.xx_contract_type_id, self.contract_type)

from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestEmployeeAllocation(TransactionCase):
    def setUp(self):
        super().setUp()

        # Create test data
        self.department = self.env["xx.allocation.department"].create(
            {
                "name": "Test Department",
                "default_percentage": 75.0,
            }
        )

        self.employee = self.env["hr.employee"].create(
            {
                "name": "Test Employee",
            }
        )

        self.allocation = self.env["xx.employee.allocation"].create(
            {
                "employee_id": self.employee.id,
                "allocation_department_id": self.department.id,
                "percentage": 50.0,
            }
        )

    def test_001_display_name(self):
        # Force recompute
        self.allocation._compute_display_name()
        self.assertEqual(self.allocation.display_name, "50.0% - Test Department")

        # Test with updated percentage
        self.allocation.percentage = 25.0
        self.allocation._compute_display_name()
        self.assertEqual(self.allocation.display_name, "25.0% - Test Department")

        # Test with changed department
        new_department = self.env["xx.allocation.department"].create(
            {
                "name": "New Department",
                "default_percentage": 60.0,
            }
        )

        self.allocation.allocation_department_id = new_department
        self.allocation._compute_display_name()
        self.assertEqual(self.allocation.display_name, "25.0% - New Department")

    def test_002_department_allocation(self):
        # Test department with default_percentage
        new_department = self.env["xx.allocation.department"].create(
            {
                "name": "Another Department",
                "default_percentage": 40.0,
            }
        )

        self.allocation.allocation_department_id = new_department
        self.allocation._onchange_allocation_department_id()
        self.assertEqual(self.allocation.percentage, 40.0)

        # Test department without default_percentage
        new_department2 = self.env["xx.allocation.department"].create(
            {
                "name": "No Default Department",
                # default_percentage not set
            }
        )

        self.allocation.allocation_department_id = new_department2
        self.allocation._onchange_allocation_department_id()
        self.assertEqual(self.allocation.percentage, 0.0)

        # Test when department is False
        self.allocation.allocation_department_id = False
        self.allocation._onchange_allocation_department_id()
        self.assertEqual(self.allocation.percentage, 0.0)

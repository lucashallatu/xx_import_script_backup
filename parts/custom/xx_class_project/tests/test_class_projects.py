from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged

from ..tests.common import CommonClassProjectTestMixin


@tagged("post_install", "-at_install")
class ClassProjectsTestCase(CommonClassProjectTestMixin, TransactionCase):
    def setUp(self):
        super().setUp()
        self._setup_class_projects()

    def test_001_class_projects(self):
        action = self.project_product_template.action_view_class_projects()
        self.assertEqual(action["res_id"], self.project.id)

        action = self.project_product.action_view_class_projects()
        self.assertEqual(action["res_id"], self.project.id)

    def test_002_pomc_product(self):
        action = self.course_1.action_view_pomc_product()
        self.assertEqual(action["res_id"], self.course_1.xx_pomc_product_id.id)

        with self.assertRaises(UserError):
            self.course_2.write({"xx_pomc_product_id": self.course_1.xx_pomc_product_id.id})

    def test_003_program_class_lines(self):
        self.pcl0.write(
            {
                "name": "Section 1",
            }
        )
        self.assertEqual(self.pcl0.name, "Section 1")

        self.assertTrue(self.project in self.course_1.xx_parent_ids)
        self.assertTrue(self.project in self.course_2.xx_parent_ids)
        self.assertTrue(self.project in self.course_3.xx_parent_ids)

        with self.assertRaises(ValueError):
            self.pcl1.write({"class_project_id": self.project.id})
        with self.assertRaises(ValueError):
            self.course_1.write({"xx_parent_ids": [(4, self.course_3.id)]})

        self.pcl1.write({"class_project_id": self.course_3.id})
        self.assertEqual(self.pcl1.class_project_id, self.course_3)

        self.assertTrue(self.project not in self.course_1.xx_parent_ids)
        self.assertTrue(self.project in self.course_2.xx_parent_ids)
        self.assertTrue(self.project in self.course_3.xx_parent_ids)

        self.pcl2.unlink()

        self.assertTrue(self.project not in self.course_1.xx_parent_ids)
        self.assertTrue(self.project not in self.course_2.xx_parent_ids)
        self.assertTrue(self.project in self.course_3.xx_parent_ids)

    def test_004_sale_order_lines(self):
        action = self.project.action_view_courses()
        self.assertEqual(action["context"]["group_by"], "xx_course_id")
        self.assertEqual(action["context"]["search_default_my_courses"], 1)

        self.assertFalse(self.env["project.project"].search([]).xx_student_sale_order_ids)

    def test_005_sync_with_sales(self):
        self.project.action_sync_with_sales()
        self.sale_order_template = self.project.xx_sale_order_template_id
        self.assertTrue(self.sale_order_template)
        # Check sale order template lines
        # Line 1: product line for main project product
        self.assertEqual(
            self.sale_order_template.sale_order_template_line_ids[0].product_id,
            self.project_product,
        )

        # Line 2: section line for program class lines
        self.assertEqual(
            self.sale_order_template.sale_order_template_line_ids[1].display_type, "line_section"
        )
        self.assertEqual(self.sale_order_template.sale_order_template_line_ids[1].name, "Section")
        self.assertFalse(self.sale_order_template.sale_order_template_line_ids[1].xx_show_details)
        self.assertTrue(
            self.sale_order_template.sale_order_template_line_ids[1].xx_show_line_amount
        )
        self.assertTrue(self.sale_order_template.sale_order_template_line_ids[1].xx_show_subtotal)
        self.assertTrue(
            self.sale_order_template.sale_order_template_line_ids[1].xx_show_section_subtotal
        )

        # Line 3: product line for course 1
        self.assertEqual(
            self.sale_order_template.sale_order_template_line_ids[2].product_id,
            self.course_1.xx_pomc_product_id,
        )
        self.assertEqual(self.sale_order_template.sale_order_template_line_ids[2].name, "Course 1")

        # Line 4: product line for course 2
        self.assertEqual(
            self.sale_order_template.sale_order_template_line_ids[3].product_id,
            self.course_2.xx_pomc_product_id,
        )
        self.assertEqual(self.sale_order_template.sale_order_template_line_ids[3].name, "Course 2")

        # Line 5: product line for course 3
        self.assertEqual(
            self.sale_order_template.sale_order_template_line_ids[4].product_id,
            self.course_3.xx_pomc_product_id,
        )
        self.assertEqual(self.sale_order_template.sale_order_template_line_ids[4].name, "Course 3")

        # check smart buttons on sale order template and project
        action_view_sot = self.project.action_view_sale_order_template()
        self.assertEqual(action_view_sot["res_id"], self.sale_order_template.id)
        action_view_project = self.sale_order_template.action_view_project()
        self.assertEqual(action_view_project["res_id"], self.project.id)

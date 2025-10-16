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

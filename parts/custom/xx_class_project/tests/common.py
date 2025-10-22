class CommonClassProjectTestMixin:
    @classmethod
    def _setup_class_projects(self):
        # Common setup logic
        self.partner_portal = self.env.ref("base.partner_demo_portal")
        self.partner_admin = self.env.ref("base.partner_admin")

        self.project = (
            self.env["project.project"]
            .with_context(default_xx_is_class_project=True, xx_class_project_mode=True)
            .create(
                {
                    "name": "Project",
                }
            )
        )

        self.project_product = self.project.xx_pomc_product_id
        self.project_product_template = self.project_product.product_tmpl_id

        self.course_1 = (
            self.env["project.project"]
            .with_context(default_xx_is_class_project=True, xx_class_project_mode=True)
            .create(
                {
                    "name": "Course 1",
                    "xx_teacher_ids": [(6, 0, [self.partner_admin.id])],
                    "xx_ects_course": 5,
                }
            )
        )

        self.course_2 = (
            self.env["project.project"]
            .with_context(default_xx_is_class_project=True, xx_class_project_mode=True)
            .create(
                {
                    "name": "Course 2",
                    "xx_ects_course": 5,
                }
            )
        )

        self.course_3 = (
            self.env["project.project"]
            .with_context(default_xx_is_class_project=True, xx_class_project_mode=True)
            .create(
                {
                    "name": "Course 3",
                    "xx_ects_course": 5,
                }
            )
        )

        self.pcl0 = self.env["xx.program.class.line"].create(
            {
                "program_project_id": self.project.id,
                "display_type": "line_section",
                "name": "Section",
                "xx_show_details": False,
            }
        )

        self.pcl1 = self.env["xx.program.class.line"].create(
            {
                "program_project_id": self.project.id,
                "class_project_id": self.course_1.id,
            }
        )

        self.pcl2 = self.env["xx.program.class.line"].create(
            {
                "program_project_id": self.project.id,
                "class_project_id": self.course_2.id,
            }
        )

        self.pcl3 = self.env["xx.program.class.line"].create(
            {
                "program_project_id": self.project.id,
                "class_project_id": self.course_3.id,
            }
        )

        # Create SO with 2 lines for course 1 and course 2
        self.sale_order = self.env["sale.order"].create(
            {
                "partner_id": self.partner_portal.id,
            }
        )

        self.sale_order_line_1 = self.env["sale.order.line"].create(
            {
                "order_id": self.sale_order.id,
                "product_id": self.course_1.xx_pomc_product_id.id,
                "product_uom_qty": 1,
            }
        )

        self.sale_order_line_2 = self.env["sale.order.line"].create(
            {
                "order_id": self.sale_order.id,
                "product_id": self.course_2.xx_pomc_product_id.id,
                "product_uom_qty": 1,
            }
        )

        self.sale_order.action_confirm()

from odoo import _, api, fields, models
from odoo.exceptions import UserError

from .globals import PROGRAM_TYPE_SELECTION, TEACHING_FORMATION_SELECTION


class Project(models.Model):
    _inherit = "project.project"

    xx_is_class_project = fields.Boolean(string="Is Class Group")
    xx_pomc_product_id = fields.Many2one(
        comodel_name="product.product",
        string="Linked Product",
        help="Relation to the product of this course unit.",
    )
    xx_student_sale_order_ids = fields.One2many(
        comodel_name="sale.order", string="Students", compute="_compute_student_sale_order_ids"
    )
    xx_program_type = fields.Selection(
        PROGRAM_TYPE_SELECTION, string="Program Type", help="Type of study program."
    )
    xx_program_id = fields.Many2one(comodel_name="xx.program", string="Program")
    xx_edition_id = fields.Many2one(comodel_name="xx.edition", string="Edition")
    xx_ects = fields.Integer(
        string="ECTS", compute="_compute_ects", store=True, help="Total ECTS of the entire study."
    )
    xx_ects_course = fields.Integer(string="ECTS Course", help="The ECTS of a course unit.")
    xx_teacher_ids = fields.Many2many(
        comodel_name="hr.employee", string="Teachers", help="Teachers of this course unit."
    )
    xx_mandatory_course = fields.Boolean(string="Mandatory Course")
    xx_teaching_format = fields.Selection(
        TEACHING_FORMATION_SELECTION,
        string="Teaching Format",
        help="In which teaching format this course unit is given.",
    )
    xx_parent_ids = fields.Many2many(
        string="Parent Projects",
        comodel_name="project.project",
        relation="project_project_parent_rel",
        column1="child_id",
        column2="parent_id",
        ondelete="cascade",
        index=True,
    )
    xx_child_ids = fields.Many2many(
        string="Child Projects",
        comodel_name="project.project",
        relation="project_project_parent_rel",
        column1="parent_id",
        column2="child_id",
    )

    xx_program_class_line_ids = fields.One2many(
        comodel_name="xx.program.class.line",
        inverse_name="program_project_id",
        string="Program Class Lines",
    )

    def _compute_student_sale_order_ids(self):
        for rec in self:
            sale_orders = self.env["sale.order"].search(
                [
                    ("state", "=", "sale"),
                    ("order_line.product_id", "=", rec.xx_pomc_product_id.id),
                ]
            )
            rec.xx_student_sale_order_ids = sale_orders

    @api.depends("xx_child_ids")
    def _compute_ects(self):
        for rec in self:
            rec.xx_ects = sum(rec.xx_child_ids.mapped("xx_ects_course"))

    @api.constrains("xx_parent_ids", "xx_child_ids")
    def check_parent_ids(self):
        if self in self.xx_parent_ids:
            raise ValueError(self.env._("Error! You cannot create recursive class groups."))
        if self.xx_parent_ids:
            for parent in self.xx_parent_ids:
                if parent.xx_parent_ids:
                    raise ValueError(
                        self.env._(
                            "Error! You cannot create an class group with more than 2 levels."
                        )
                    )

    @api.model_create_multi
    def create(self, vals_list):
        res = super().create(vals_list)
        class_project_mode = self.env.context.get("xx_class_project_mode", False)
        if class_project_mode:
            product = self.env["product.product"].create(
                {
                    "name": vals_list[0].get("name", "New Class Product"),
                    "type": "service",
                }
            )
            res.xx_pomc_product_id = product
        return res

    def action_view_pomc_product(self):
        self.ensure_one()
        return {
            "name": "Product",
            "type": "ir.actions.act_window",
            "res_model": "product.product",
            "view_mode": "form",
            "res_id": self.xx_pomc_product_id.id,
        }

    @api.constrains("xx_pomc_product_id")
    def _check_xx_pomc_product_id(self):
        if (
            self.xx_pomc_product_id
            and len(
                self.env["project.project"].search(
                    [("xx_pomc_product_id", "=", self.xx_pomc_product_id.id)]
                )
            )
            > 1
        ):
            raise UserError(
                _(
                    "A product can only be linked to one class group. "
                    "Please select a different product."
                )
            )

    def action_view_courses(self):
        courses = self.env["project.project"].search(
            [
                ("xx_is_class_project", "=", True),
                ("xx_parent_ids", "!=", False),
            ]
        )
        return {
            "type": "ir.actions.act_window",
            "res_model": "sale.order.line",
            "domain": [("id", "in", courses.xx_student_sale_order_ids.order_line.ids)],
            "context": {
                "create": False,
                "delete": False,
                "edit": False,
                "group_by": "xx_course_id",
                "search_default_my_courses": 1,
            },
            "name": _("Course overview"),
            "view_mode": "list",
            "views": [
                [self.env.ref("xx_class_project.course_overview_list_view").id, "list"],
            ],
        }

    def action_sync_with_sales(self):
        pass

from odoo import api, fields, models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    xx_project_id = fields.Many2one(
        comodel_name="project.project", compute="_compute_project_id", string="Project", store=True
    )
    xx_course_id = fields.Many2one(
        comodel_name="project.project", compute="_compute_project_id", string="Course", store=True
    )

    @api.depends("product_id")
    def _compute_project_id(self):
        for rec in self:
            if rec.product_id.xx_class_project_id:
                course = rec.product_id.xx_class_project_id
                # TODO, needs to fetch xx_project_id from sale_order when
                #  'Sync with Sales' is implemented, instead of
                #  ("xx_pomc_product_id", "=", course.xx_parent_ids.xx_pomc_product_id.id)
                project = self.env["project.project"].search(
                    [
                        ("xx_is_class_project", "=", True),
                        ("xx_pomc_product_id", "=", course.xx_parent_ids.xx_pomc_product_id.id),
                        ("xx_child_ids", "in", [course.id]),
                        ("xx_parent_ids", "=", False),
                    ],
                    limit=1,
                )
                rec.xx_course_id = course
                rec.xx_project_id = project
            else:
                rec.xx_course_id = False
                rec.xx_project_id = False

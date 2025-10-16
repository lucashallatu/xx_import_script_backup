from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    xx_class_project_id = fields.Many2one(
        comodel_name="project.project",
        compute="_compute_class_project_id",
        string="Class Group",
    )

    def _compute_class_project_id(self):
        for rec in self:
            project = self.env["project.project"].search(
                [
                    ("xx_is_class_project", "=", True),
                    ("xx_pomc_product_id", "=", rec.product_variant_id.id),
                ],
                limit=1,
            )
            rec.xx_class_project_id = project

    def action_view_class_projects(self):
        self.ensure_one()
        return {
            "name": "Class Projects",
            "type": "ir.actions.act_window",
            "res_model": "project.project",
            "view_mode": "form",
            "res_id": self.xx_class_project_id.id,
        }

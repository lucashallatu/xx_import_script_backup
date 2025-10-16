from odoo import fields, models


class ProductProduct(models.Model):
    _inherit = "product.product"

    xx_class_project_id = fields.Many2one(
        comodel_name="project.project", related="product_tmpl_id.xx_class_project_id"
    )

    def action_view_class_projects(self):
        self.ensure_one()
        return {
            "name": "Class Projects",
            "type": "ir.actions.act_window",
            "res_model": "project.project",
            "view_mode": "form",
            "res_id": self.xx_class_project_id.id,
        }

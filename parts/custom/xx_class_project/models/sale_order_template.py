from odoo import fields, models


class SaleOrderTemplate(models.Model):
    _inherit = "sale.order.template"

    name = fields.Char(translate=True)
    xx_project_id = fields.Many2one(comodel_name="project.project", string="Class Group")

    def action_view_project(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": "Project",
            "res_model": "project.project",
            "view_mode": "form",
            "res_id": self.xx_project_id.id,
        }

from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    xx_project_id = fields.Many2one(comodel_name="project.project", string="Project")

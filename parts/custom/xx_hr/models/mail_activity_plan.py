from odoo import fields, models


class MailActivityPlan(models.Model):
    _inherit = "mail.activity.plan"

    xx_contract_type_ids = fields.Many2many(
        comodel_name="hr.contract.type",
        string="Contract Types",
        help="Select contract type for this plan",
    )

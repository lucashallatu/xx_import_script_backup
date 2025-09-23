from odoo import fields, models

from ..globals import ORDER_TYPES


class SaleOrderTemplate(models.Model):
    _inherit = "sale.order.template"

    xx_order_type = fields.Selection(
        selection=ORDER_TYPES,
        string="Type",
        help="In which context will the products be offered? ",
    )

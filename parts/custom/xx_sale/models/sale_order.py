from odoo import api, fields, models

from ..globals import ORDER_TYPES


class SaleOrder(models.Model):
    _inherit = "sale.order"

    xx_order_type = fields.Selection(
        selection=ORDER_TYPES,
        string="Type",
        help="In which context will the products be offered? ",
    )

    @api.onchange("sale_order_template_id")
    def _onchange_sale_order_template_id(self):
        res = super()._onchange_sale_order_template_id()  # keep default template behavior
        if self.sale_order_template_id and self.sale_order_template_id.xx_order_type:
            self.xx_order_type = self.sale_order_template_id.xx_order_type
        return res

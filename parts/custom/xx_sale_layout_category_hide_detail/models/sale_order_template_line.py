from odoo import fields, models


class SaleOrderTemplateLine(models.Model):
    _inherit = "sale.order.template.line"

    xx_show_details = fields.Boolean(string="Show Details", default=True)
    xx_show_section_subtotal = fields.Boolean(
        string="Show Section Subtotal",
        default=True,
        help="Uncheck this if you want to hide the subtotal on section part",
    )
    xx_show_subtotal = fields.Boolean(string="Show Subtotal", default=True)
    xx_show_line_amount = fields.Boolean(string="Show Line Amount", default=True)

    def _prepare_order_line_values(self):
        res = super()._prepare_order_line_values()
        res["show_details"] = self.xx_show_details
        res["show_subtotal"] = self.xx_show_subtotal
        res["show_line_amount"] = self.xx_show_line_amount
        res["show_section_subtotal"] = self.xx_show_section_subtotal
        return res

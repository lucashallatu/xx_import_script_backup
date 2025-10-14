from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    xx_show_shopping_cart_header = fields.Selection(
        related="website_id.xx_show_shopping_cart_header", readonly=False
    )

    xx_alternative_cart_icon = fields.Binary(
        related="website_id.xx_alternative_cart_icon", readonly=False
    )

import base64

from odoo import fields, models, tools


class Website(models.Model):
    _inherit = "website"

    xx_show_shopping_cart_header = fields.Selection(
        [
            ("show_default", "Show default shopping cart icon"),
            ("hide", "Hide shopping cart in header"),
            ("show_alternative", "Change default shopping cart icon"),
        ],
        string="Shopping cart in header",
        default="show_default",
    )

    def _default_favicon(self):
        with tools.file_open("web/static/img/favicon.ico", "rb") as f:
            return base64.b64encode(f.read())

    xx_alternative_cart_icon = fields.Binary(string="Shopping cart icon", default=_default_favicon)

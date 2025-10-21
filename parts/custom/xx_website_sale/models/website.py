import base64

from odoo import _lt, fields, models, tools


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

    def _get_checkout_step_list(self):
        res = super()._get_checkout_step_list()
        for step in res:
            step_routes, step_data = step
            if "website_sale.cart" in step_routes:
                step_data["main_button"] = _lt("Confirm")
                step_data["back_button"] = False
            if "website_sale.checkout" in step_routes or "website_sale.address" in step_routes:
                step_data["name"] = _lt("Client Information")
                step_data["main_button"] = _lt("Confirm")
                step_data["back_button"] = _lt("Back to overview")
            if "website_sale.extra_info" in step_routes:
                step_data["main_button"] = _lt("Confirm")
                step_data["back_button"] = _lt("Back to client information")
            if "website_sale.payment" in step_routes:
                step_data["back_button"] = _lt("Back to client information")
        return res

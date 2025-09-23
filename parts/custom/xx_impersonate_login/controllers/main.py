from odoo import http
from odoo.http import request

from odoo.addons.website_sale.controllers.main import WebsiteSale


class WebsiteSale(WebsiteSale):
    @http.route("/impersonate/back_to_origin_login", type="http", auth="user", website=True)
    def back_to_origin(self):
        request.env.user.back_to_origin_login()
        # Clear any existing sale order from the session to prevent
        # the admin taking over sale orders after ending impersonation
        request.env["website"].get_current_website().sale_reset()
        request.session["sale_last_order_id"] = False

        return request.redirect("/web")

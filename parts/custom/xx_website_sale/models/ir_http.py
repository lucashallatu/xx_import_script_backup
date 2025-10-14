from odoo import models


class IrHttp(models.AbstractModel):
    _inherit = "ir.http"

    @classmethod
    def _get_translation_frontend_modules_name(cls):  # pragma: no cover
        mods = super()._get_translation_frontend_modules_name()
        return mods + ["xx_website_sale"]

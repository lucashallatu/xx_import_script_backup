from odoo import models


class ResPartner(models.Model):
    _inherit = "res.partner"

    def action_see_documents(self):
        res = super().action_see_documents()
        res["context"]["searchpanel_default_folder_id"] = self.env.ref(
            "xx_documents.document_contacts_folder"
        ).id
        return res

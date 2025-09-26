from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    xx_same_email_partner_id: "ResPartner" = fields.Many2one(
        comodel_name="res.partner",
        string="Partner with same email",
        compute="_compute_same_email_partner_id",
    )

    @api.depends("email", "company_id", "company_registry")
    def _compute_same_email_partner_id(self):
        for partner in self:
            # use _origin to deal with onchange()
            partner_id = partner._origin.id
            # active_test = False because if a partner has been deactivated
            # you still want to raise the error,
            # so that you can reactivate it instead of creating a new one,
            # which would lose its history.
            Partner = self.with_context(active_test=False).sudo()

            domain = [
                ("email", "=", partner.email),
            ]
            if partner.company_id:
                domain += [("company_id", "in", [False, partner.company_id.id])]
            if partner_id:
                domain += [("id", "!=", partner_id), "!", ("id", "child_of", partner_id)]
            # skip the check for empty email
            should_check_email = partner.email and len(partner.email) > 1

            partner.xx_same_email_partner_id = (
                should_check_email and not partner.parent_id and Partner.search(domain, limit=1)
            )

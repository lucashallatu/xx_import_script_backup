from odoo import api, fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    xx_allowed_user_types = fields.Selection(
        [
            ("none", "No one"),
            ("portal", "Portal users"),
            ("all", "All users"),
        ],
        string="Can impersonate as",
        default="none",
    )

    xx_is_portal_user = fields.Boolean(compute="_compute_is_portal_user", store=True, index=True)

    @api.depends("groups_id")
    def _compute_is_portal_user(self):
        """Compute whether the user is a portal user, based on group."""
        portal_group = self.env.ref("base.group_portal")
        for user in self:
            user.xx_is_portal_user = portal_group in user.groups_id

    @api.model
    def action_impersonate_login(self):
        res = super().action_impersonate_login()
        user = self.env.user
        if user:
            if user.xx_allowed_user_types == "portal":
                res["domain"] = [
                    ("id", "!=", user.id),
                    ("xx_is_portal_user", "=", True),
                ]
            elif user.xx_allowed_user_types == "none":
                res["domain"] = [("id", "=", -1)]
            else:
                res["domain"] = [("id", "!=", user.id)]
        res["context"] = {"create": False}
        return res

    def _is_impersonate_user(self):
        res = super()._is_impersonate_user()
        if self.xx_allowed_user_types == "none":
            return False
        return res

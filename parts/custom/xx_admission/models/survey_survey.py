from odoo import api, fields, models


class Survey(models.Model):
    _inherit = "survey.survey"

    survey_type = fields.Selection(
        selection_add=[("admission", "Admission")], ondelete={"admission": "set default"}
    )

    @api.depends("survey_type")
    @api.depends_context("uid")
    def _compute_allowed_survey_types(self):
        res = super()._compute_allowed_survey_types()
        if self.env.user.has_group("survey.group_survey_user"):
            self.allowed_survey_types = (self.allowed_survey_types or []) + ["admission"]
        return res

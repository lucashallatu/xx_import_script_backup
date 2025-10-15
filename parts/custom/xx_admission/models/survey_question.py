from odoo import fields, models


class SurveyQuestionAnswer(models.Model):
    _inherit = "survey.question.answer"

    xx_admission_tag_ids = fields.Many2many(
        comodel_name="xx.admission.tag", string="Admission Tags"
    )

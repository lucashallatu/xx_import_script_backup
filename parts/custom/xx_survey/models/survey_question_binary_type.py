from odoo import fields, models


class SurveyQuestionBinaryType(models.Model):
    _name = "xx.survey.question.binary.type"
    _description = "Survey Question Binary Type"

    name = fields.Char()
    binary_type = fields.Char(help="MIME type of the binary file")

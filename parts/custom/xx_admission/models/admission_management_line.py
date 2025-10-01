from odoo import fields, models


class AdmissionManagementLine(models.Model):
    _name = "xx.admission.management.line"
    _description = "Admission Management Line"
    _order = "sequence, id"

    sequence = fields.Integer(default=10)
    project_id = fields.Many2one(comodel_name="project.project", string="Project")
    survey_id = fields.Many2one(comodel_name="survey.survey", string="Survey")
    admission_tag_open_survey_id = fields.Many2one(
        comodel_name="xx.admission.tag", string="Label to open survey"
    )
    admission_tag_survey_filled_id = fields.Many2one(
        comodel_name="xx.admission.tag", string="Label to set once survey filled in"
    )

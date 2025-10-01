from odoo import fields, models


class SurveyUserInput(models.Model):
    _inherit = "survey.user_input"

    xx_project_task_id = fields.Many2one(comodel_name="project.task")

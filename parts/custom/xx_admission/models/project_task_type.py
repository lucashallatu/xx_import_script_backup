from odoo import fields, models


class ProjectTaskType(models.Model):
    _inherit = "project.task.type"

    xx_for_admission = fields.Boolean()

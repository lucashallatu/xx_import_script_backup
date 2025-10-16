from odoo import fields, models

from .globals import PROGRAM_TYPE_SELECTION


class Program(models.Model):
    _name = "xx.program"
    _description = "Program"

    name = fields.Char(required=True, translate=True)
    program_type = fields.Selection(PROGRAM_TYPE_SELECTION, help="Type of study program.")

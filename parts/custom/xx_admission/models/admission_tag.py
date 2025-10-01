from odoo import fields, models


class AdmissionTag(models.Model):
    _name = "xx.admission.tag"
    _description = "Admission Tag"
    _order = "sequence, id"

    name = fields.Char(required=True, translate=True)
    sequence = fields.Integer(default=10)

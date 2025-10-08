from odoo import fields, models


class AllocationDepartment(models.Model):
    _name = "xx.allocation.department"
    _description = "Department Allocation"

    name = fields.Char(required=True, translate=True)
    default_percentage = fields.Float()

from odoo import api, fields, models


class EmployeeAllocation(models.Model):
    _name = "xx.employee.allocation"
    _description = "Employee Allocation"

    employee_id = fields.Many2one(comodel_name="hr.employee", required=True, ondelete="cascade")
    allocation_department_id = fields.Many2one(
        comodel_name="xx.allocation.department", string="Department Allocation"
    )
    percentage = fields.Float()
    display_name = fields.Char(compute="_compute_display_name", store=True)

    @api.depends("allocation_department_id", "percentage")
    def _compute_display_name(self):
        for rec in self:
            rec.display_name = f"{rec.percentage}% - {rec.allocation_department_id.name}"

    @api.onchange("allocation_department_id")
    def _onchange_allocation_department_id(self):
        for rec in self:
            rec.percentage = (
                rec.allocation_department_id.default_percentage
                if rec.allocation_department_id
                else 0.0
            )

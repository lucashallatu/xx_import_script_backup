from odoo import _, api, fields, models


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    xx_contract_type_id = fields.Many2one(
        comodel_name="hr.contract.type",
        string="Contract Type",
        help="Contract type of the employee",
    )
    xx_employee_allocation_ids = fields.One2many(
        comodel_name="xx.employee.allocation",
        inverse_name="employee_id",
        string="Allocation",
        help="% allocation between research / faculty / citizenship & coaching",
    )
    xx_sd_worx_identifier = fields.Char(
        string="SD Worx ID", help="External identifier for SD Worx integration"
    )

    @api.constrains("xx_employee_allocation_ids")
    def _check_allocation_percentage(self):
        for employee in self:
            total_percentage = sum(employee.xx_employee_allocation_ids.mapped("percentage"))
            if total_percentage != 1:
                raise ValueError(
                    _("Total allocation percentage for employee %s should be 100%.") % employee.name
                )

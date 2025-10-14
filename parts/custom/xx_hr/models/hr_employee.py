from odoo import _, api, fields, models


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    xx_contract_type_id = fields.Many2one(
        comodel_name="hr.contract.type",
        string="Contract Type",
        help="Contract type of the employee",
        compute="_compute_contract_type",
    )
    xx_employee_allocation_ids = fields.One2many(
        comodel_name="xx.employee.allocation",
        inverse_name="employee_id",
        string="Allocation",
        help="% allocation between research / teaching / citizenship & coaching",
    )
    xx_allocation_department_ids = fields.Many2many(
        comodel_name="xx.allocation.department",
        string="Allocation Departments",
        compute="_compute_allocation_departments",
        store=True,
    )
    xx_sd_worx_identifier = fields.Char(
        string="SD Worx ID", help="External identifier for SD Worx integration"
    )

    def _compute_contract_type(self):
        for employee in self:
            contract = employee.contract_id
            employee.xx_contract_type_id = contract.contract_type_id if contract else False

    @api.onchange("category_ids")
    def _onchange_employee_allocation_ids(self):
        allocation_departments = (
            self.env.ref("xx_hr.allocation_department_research"),
            self.env.ref("xx_hr.allocation_department_teaching"),
            self.env.ref("xx_hr.allocation_department_citizenship_and_coaching"),
        )
        employee = self._origin
        employee_allocations = self.env["xx.employee.allocation"]
        academic_tag = self.env.ref("xx_hr.employee_label_academic")
        if allocation_departments and academic_tag.id in self.category_ids.ids:
            for department in allocation_departments:
                employee_allocation = self.env["xx.employee.allocation"].search(
                    [
                        ("employee_id", "=", employee.id),
                        ("allocation_department_id", "=", department.id),
                    ],
                    limit=1,
                )
                if employee_allocation:
                    employee_allocations += employee_allocation
                else:
                    employee_allocations += employee_allocation.create(
                        {
                            "employee_id": employee.id,
                            "allocation_department_id": department.id,
                            "percentage": department.default_percentage,
                        }
                    )
        self.xx_employee_allocation_ids = employee_allocations

    @api.constrains("xx_employee_allocation_ids")
    def _check_allocation_percentage(self):
        for employee in self:
            if (
                self.env.ref("xx_hr.employee_label_academic") in employee.category_ids
                and employee.xx_employee_allocation_ids
            ):
                total_percentage = sum(employee.xx_employee_allocation_ids.mapped("percentage"))
                if total_percentage != 1:
                    raise ValueError(
                        _("Total allocation percentage for employee {} should be 100%.").format(
                            employee.name
                        )
                    )

    @api.depends("xx_employee_allocation_ids.allocation_department_id")
    def _compute_allocation_departments(self):
        for employee in self:
            employee.xx_allocation_department_ids = employee.xx_employee_allocation_ids.mapped(
                "allocation_department_id"
            )

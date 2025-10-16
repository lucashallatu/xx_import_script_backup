import ast

from odoo import api, fields, models


class Project(models.Model):
    _inherit = "project.project"

    xx_is_admission = fields.Boolean(string="Is Admission")
    xx_admission_tag_completion_id = fields.Many2one(
        comodel_name="xx.admission.tag", string="Admission label that signifies completion"
    )
    xx_admission_fee_required = fields.Boolean(string="Admission fee required?")
    xx_admission_fee_product_id = fields.Many2one(
        comodel_name="product.product", string="Admission fee product"
    )
    xx_admission_tag_paid_id = fields.Many2one(
        comodel_name="xx.admission.tag", string="Admission label to set when admission fee is paid"
    )

    xx_admission_management_line_ids = fields.One2many(
        comodel_name="xx.admission.management.line",
        inverse_name="project_id",
        string="Admission Management Lines",
    )

    @api.model_create_multi
    def create(self, vals_list):
        res = super().create(vals_list)
        admission_mode = self.env.context.get("xx_admission_mode", False)
        if admission_mode:
            task_types = (
                self.env["project.task.type"].sudo().search([("xx_for_admission", "=", True)])
            )
            res.type_ids = task_types
        return res

    def action_view_tasks(self):
        if self.xx_is_admission:
            action = (
                self.env["ir.actions.act_window"]
                .with_context(active_id=self.id)
                ._for_xml_id("xx_admission.act_project_project_2_project_task_all_admission")
            )
            action["display_name"] = self.name
            context = action["context"].replace("active_id", str(self.id))
            context = ast.literal_eval(context)
            context.update(
                {
                    "create": self.active,
                    "active_test": self.active,
                }
            )
            action["context"] = context
            return action
        return super().action_view_tasks()

from odoo import api, models


class MailActivitySchedule(models.TransientModel):
    _inherit = "mail.activity.schedule"

    @api.depends("res_ids", "res_model_id")
    def _compute_plan_available_ids(self):
        super()._compute_plan_available_ids()
        for scheduler in self:
            if scheduler.res_ids and scheduler.res_model and scheduler.res_model == "hr.employee":
                applied_on = scheduler._get_applied_on_records()
                contract_types = applied_on.mapped("xx_contract_type_id")
                contract_type_ids = set(contract_types.ids)
                available_plans = scheduler.plan_available_ids
                available_plans = available_plans.filtered(
                    lambda x: not x.xx_contract_type_ids
                    or bool(set(x.xx_contract_type_ids.ids) & contract_type_ids)  # noqa: B023
                )
                scheduler.plan_available_ids = available_plans
        return

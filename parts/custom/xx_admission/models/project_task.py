from odoo import api, fields, models


class ProjectTask(models.Model):
    _inherit = "project.task"

    xx_is_admission = fields.Boolean(string="Is Admission")
    xx_survey_user_input_ids = fields.One2many(
        comodel_name="survey.user_input", inverse_name="xx_project_task_id"
    )
    xx_admission_tag_ids = fields.Many2many(
        comodel_name="xx.admission.tag", string="Admission Tags"
    )

    name = fields.Char(compute="_compute_name", store=True, readonly=False)

    @api.model_create_multi
    def create(self, vals_list):
        # when project task is an admission task, set the task name to the partner name
        for vl in vals_list:
            if not vl.get("display_name", False):
                project = self.env["project.project"].sudo().browse(vl.get("project_id", False))
                partner = self.env["res.partner"].sudo().browse(vl.get("partner_id", False))
                if project and project.xx_is_admission and partner:
                    vl["display_name"] = partner.name
        res = super().create(vals_list)
        for rec in res:
            is_admission = rec.project_id.xx_is_admission
            if is_admission:
                rec.xx_is_admission = is_admission
                for ml_id in rec.project_id.xx_admission_management_line_ids:
                    if ml_id.survey_id and rec.partner_id:
                        survey_user_input = ml_id.survey_id._create_answer(partner=rec.partner_id)
                        if survey_user_input:
                            survey_user_input.xx_project_task_id = rec
        return res

    @api.depends("partner_id")
    def _compute_name(self):
        for rec in self:
            if rec.project_id.xx_is_admission:
                rec.name = rec.partner_id.name

    def _compute_access_url(self):
        super()._compute_access_url()
        for task in self:
            if task.xx_is_admission:
                task.access_url = f"/my/applications/{task.id}"
            else:
                task.access_url = f"/my/tasks/{task.id}"
        return

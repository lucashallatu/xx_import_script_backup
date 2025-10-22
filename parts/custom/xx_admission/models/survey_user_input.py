from odoo import fields, models


class SurveyUserInput(models.Model):
    _inherit = "survey.user_input"

    xx_project_task_id = fields.Many2one(comodel_name="project.task")

    def _mark_done(self):
        res = super()._mark_done()
        for user_input in self:
            if user_input.xx_project_task_id:
                tags = self.env["xx.admission.tag"]
                for user_input_line in user_input.user_input_line_ids.filtered(
                    lambda x: x.answer_type == "suggestion"
                ):
                    if (
                        user_input_line.suggested_answer_id
                        and user_input_line.suggested_answer_id.xx_admission_tag_ids
                    ):
                        tags |= user_input_line.suggested_answer_id.xx_admission_tag_ids
                    if tags:
                        user_input.xx_project_task_id.xx_admission_tag_ids |= tags
        return res

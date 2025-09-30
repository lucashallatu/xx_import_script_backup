from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class SurveyUserInputLine(models.Model):
    _inherit = "survey.user_input.line"

    answer_type = fields.Selection(
        selection_add=[
            ("binary", "Binary"),
            ("multi_binary", "Multi: Binary"),
        ]
    )
    xx_answer_binary_ids = fields.One2many(
        comodel_name="xx.survey.user_input.line_binary",
        inverse_name="input_line_id",
        readonly=True,
    )

    @api.constrains("skipped", "answer_type")
    def _check_answer_type_skipped(self):
        super_check = self
        for line in self:
            if line.answer_type not in ("binary", "multi_binary"):
                continue
            super_check -= line
            field_name = "xx_answer_binary_ids"
            if field_name and not line[field_name]:
                raise ValidationError(_("The answer must be in the right type"))
        return super(SurveyUserInputLine, super_check)._check_answer_type_skipped()

    @api.constrains(
        "question_id",
        "answer_type",
        "xx_answer_binary_ids",
    )
    def _check_binary_answer(self):
        for rec in self:
            if (
                rec.question_id.question_type not in ("binary", "multi_binary")
                or not rec.answer_type
                or rec.answer_type not in ("binary", "multi_binary")
            ):
                continue
            max_bytes = rec.question_id._max_filesize_bytes()
            allowed_types = (
                rec.question_id._allowed_binary_types()
                if rec.question_id.xx_allowed_filemimetypes
                else set()
            )

            has_size_violation = False
            has_type_violation = False

            for answer_binary in rec.xx_answer_binary_ids:
                if max_bytes and answer_binary.value_binary_size > max_bytes:
                    has_size_violation = True
                if allowed_types and answer_binary.value_binary_type not in allowed_types:
                    has_type_violation = True

            if has_type_violation:
                raise ValidationError(rec.question_id._msg_disallowed_filetypes())
            if has_size_violation:
                raise ValidationError(rec.question_id._msg_file_too_large())

    def _compute_display_name(self):
        super()._compute_display_name()
        for line in self:
            if line.answer_type == "binary" and line.xx_answer_binary_ids:
                line.display_name = line.xx_answer_binary_ids.filename
            if line.answer_type == "multi_binary" and line.xx_answer_binary_ids:
                line.display_name = _("%s File(s)") % len(line.xx_answer_binary_ids)
        return True

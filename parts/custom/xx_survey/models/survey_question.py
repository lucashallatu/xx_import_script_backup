import base64
import contextlib

from odoo import _, fields, models
from odoo.tools.mimetypes import guess_mimetype


class SurveyQuestion(models.Model):
    _inherit = "survey.question"

    question_type = fields.Selection(
        selection_add=[
            ("binary", "Binary"),
            ("multi_binary", "Multiple: Binary"),
        ]
    )

    xx_max_filesize = fields.Integer(
        string="Max Filesize",
        default="50",
        help="Maximum filesize per file, expressed in MB. Set to 0 to allow any size.",
    )

    xx_allowed_filemimetypes = fields.Many2many(
        string="Allowed Filetypes",
        comodel_name="xx.survey.question.binary.type",
        help="Choose the allowed filetype(s)",
        ondelete="restrict",
    )

    def _format_allowed_filetypes(self):
        """Return a localized, human-readable list of allowed filetype names.
        e.g., "png", "png and jpg", or "png, jpg and pdf".
        """
        self.ensure_one()
        names = self.xx_allowed_filemimetypes.mapped("name")
        if not names:
            return ""
        if len(names) == 1:
            return names[0]
        if len(names) == 2:
            return _(" and ").join(names)
        return ", ".join(names[:-1]) + _(" and ") + names[-1]

    def _allowed_binary_types(self):
        """Return a set of allowed mimetypes (binary_type) for quick membership checks."""
        self.ensure_one()
        return set(self.xx_allowed_filemimetypes.mapped("binary_type"))

    def _max_filesize_bytes(self):
        """Return the max file size in bytes, or 0 if unlimited."""
        self.ensure_one()
        return int(self.xx_max_filesize) * 1024 * 1024 if self.xx_max_filesize else 0

    def _msg_disallowed_filetypes(self):
        """Return the localized error message for disallowed file types."""
        self.ensure_one()
        return _("Only files with extension(s) {} are allowed.").format(
            self._format_allowed_filetypes()
        )

    def _msg_file_too_large(self):
        """Return the localized error message for file size exceeded."""
        self.ensure_one()
        return _("A file cannot exceed {} MB in size.").format(self.xx_max_filesize)

    def validate_question(self, answer, comment=None):
        if self.question_type in ("binary", "multi_binary"):
            return self.validate_binary(answer)
        return super().validate_question(answer, comment=comment)

    def validate_binary(self, answers):
        self.ensure_one()
        errors = {}
        # Empty answer to mandatory question
        if self.constr_mandatory and not answers:
            errors.update({self.id: self.constr_error_msg})
        if answers:
            if not isinstance(answers, (list | tuple)):
                answers = [answers]
            has_type_violation = False
            has_size_violation = False
            for answer in answers:
                try:
                    data = answer.get("data")
                    filesize = data and (len(data) * 3) / 4 - str(data).count("=", -2) or 0
                    filemimetype = data and guess_mimetype(base64.b64decode(data)) or False
                    answer.update(
                        {
                            "size": filesize,
                            "type": filemimetype,
                        }
                    )
                except ValueError:
                    errors.update({self.id: "This is not a file"})
                    return errors
                with contextlib.suppress(Exception):
                    # 0 answer to mandatory question
                    if self.constr_mandatory and not data:
                        errors.update({self.id: self.constr_error_msg})
                    else:
                        if (
                            self.xx_allowed_filemimetypes
                            and filemimetype not in self._allowed_binary_types()
                        ):
                            has_type_violation = True

                        max_bytes = self._max_filesize_bytes()
                        if max_bytes and filesize > max_bytes:
                            has_size_violation = True
            # Apply aggregated violations once (type takes priority over size)
            if has_type_violation:
                errors.update({self.id: self._msg_disallowed_filetypes()})
            elif has_size_violation:
                errors.update({self.id: self._msg_file_too_large()})
        return errors

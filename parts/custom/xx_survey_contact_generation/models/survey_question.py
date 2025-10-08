from odoo import api, fields, models


class SurveyQuestion(models.Model):
    _inherit = "survey.question"

    xx_allowed_field_domain = fields.Binary(
        string="Allowed Field Domain",
        compute="_compute_xx_allowed_field_domain",
    )
    xx_res_partner_field_id = fields.Many2one(
        string="Contact field",
        comodel_name="ir.model.fields",
    )

    @api.depends("question_type")
    def _compute_xx_allowed_field_domain(self):
        type_mapping = {
            "char_box": ["char", "html"],
            "text_box": ["char"],
            "numerical_box": ["integer", "float", "html", "char"],
            "date": ["date", "char"],
            "datetime": ["datetime", "html", "char"],
            "simple_choice": ["many2one", "html", "char"],
            "multiple_choice": ["many2many", "html", "char"],
        }
        for record in self:
            allowed_types = type_mapping.get(record.question_type, [])
            domain = [
                ("model", "=", "res.partner"),
                ("ttype", "in", allowed_types),
                ("store", "=", True),
                ("readonly", "=", False),
            ]
            record.xx_allowed_field_domain = domain

    @api.onchange("question_type")
    def _onchange_question_type(self):
        """Clear the contact field, to prevent unexpected behaviour"""
        for rec in self:
            rec.xx_res_partner_field_id = None


class SurveyQuestionAnswer(models.Model):
    _inherit = "survey.question.answer"

    xx_res_partner_field_id = fields.Many2one(related="question_id.xx_res_partner_field_id")
    xx_res_partner_field_resource_ref = fields.Reference(
        string="Contact field value",
        selection=lambda self: self._selection_res_partner_field_resource_ref(),
    )

    @api.model
    def default_get(self, fields):
        result = super().default_get(fields)
        if (
            not result.get("xx_res_partner_field_id")
            or "xx_res_partner_field_resource_ref" not in fields
        ):
            return result
        partner_field = self.env["ir.model.fields"].browse(result["xx_res_partner_field_id"])
        # Otherwise we'll just use the value (char, text)
        if partner_field.ttype not in {"many2one", "many2many"}:
            return result
        res = self.env[partner_field.relation].search([], limit=1)
        if res:
            result["xx_res_partner_field_resource_ref"] = f"{partner_field.relation},{res.id}"
        return result

    @api.model
    def _selection_res_partner_field_resource_ref(self):
        return [(model.model, model.name) for model in self.env["ir.model"].search([])]

    @api.onchange("xx_res_partner_field_resource_ref")
    def _onchange_xx_res_partner_field_resource_ref(self):
        """Set the default value as the name, although we can change it"""
        if self.xx_res_partner_field_resource_ref:
            self.value = self.xx_res_partner_field_resource_ref.display_name or ""

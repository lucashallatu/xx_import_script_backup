from markupsafe import Markup, escape

from odoo import _, models


class SurveyUserInput(models.Model):
    _inherit = "survey.user_input"

    def _prepare_partner(self):
        """Extract partner values from the answers"""
        self.ensure_one()
        eligible_inputs = self.user_input_line_ids.filtered(
            lambda x: x.question_id.xx_res_partner_field_id and not x.skipped
        )
        basic_inputs = eligible_inputs.filtered(
            lambda x: x.answer_type not in {"suggestion"}
            and x.question_id.xx_res_partner_field_id.name not in {"comment"}
        )
        vals = {
            line.question_id.xx_res_partner_field_id.name: line[f"value_{line.answer_type}"]
            for line in basic_inputs
        }
        for line in eligible_inputs - basic_inputs:
            field_name = line.question_id.xx_res_partner_field_id.name
            if line.question_id.xx_res_partner_field_id.ttype == "many2one":
                vals[field_name] = line.suggested_answer_id.xx_res_partner_field_resource_ref.id
            elif line.question_id.xx_res_partner_field_id.ttype == "many2many":
                vals.setdefault(field_name, [])
                vals[field_name] += [
                    (4, line.suggested_answer_id.xx_res_partner_field_resource_ref.id)
                ]
            # We'll use the comment field to add any other infos
            elif field_name == "comment":
                vals.setdefault("comment", "")
                value = (
                    line.suggested_answer_id.value
                    if line.answer_type == "suggestion"
                    else line[f"value_{line.answer_type}"]
                )
                vals["comment"] += f"\n{line.question_id.title}: {value}"
            else:
                if line.question_id.question_type == "multiple_choice":
                    if not vals.get(field_name):
                        vals[field_name] = line.suggested_answer_id.value
                    else:
                        vals[field_name] += line.suggested_answer_id.value
                else:
                    vals[field_name] = line.suggested_answer_id.value
        return vals

    def _mark_done(self):
        """Generate the contact when the survey is submitted"""
        messages = []
        for user_input in self:
            vals = user_input._prepare_partner()
            partner = self.partner_id
            if partner:
                for partner_input in self.user_input_line_ids.filtered(
                    lambda x: x.question_id.xx_res_partner_field_id and not x.skipped
                ):
                    messages.append(f"""
                        <li>
                            <span class='me-1 px-1 text-muted fw-bold'>
                                {partner_input.question_id.title}
                            </span>
                            <i class='fa fa-long-arrow-right mx-1 text-600'/>
                            <span class='me-1 fw-bold text-info'>
                                {partner_input.display_name}
                            </span>
                        </li>
                    """)
                if messages:
                    html_body = Markup(
                        "<p class='pb-1'><b>{title}:</b></p>" "<ul>{messages}</ul>".format(
                            title=escape(_("Survey results")), messages="".join(messages)
                        )
                    )
                    partner.message_post(body=html_body)
                partner.write(vals)
        return super()._mark_done()

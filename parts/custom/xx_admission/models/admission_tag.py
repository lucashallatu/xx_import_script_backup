from random import randint

from odoo import api, fields, models


class AdmissionTag(models.Model):
    _name = "xx.admission.tag"
    _description = "Admission Tag"
    _order = "sequence, id"

    def _get_default_color(self):
        return randint(1, 11)

    name = fields.Char(required=True, translate=True)
    sequence = fields.Integer(default=10)
    color = fields.Integer(
        default=_get_default_color,
        help="Transparent tags are not visible in the kanban view of your projects and tasks.",
    )
    task_ids = fields.Many2many("project.task", string="Tasks")

    _sql_constraints = [
        ("name_uniq", "unique (name)", "A tag with the same name already exists."),
    ]

    @api.model
    def name_create(self, name):
        existing_tag = self.search([("name", "=ilike", name.strip())], limit=1)
        if existing_tag:
            return existing_tag.id, existing_tag.display_name
        return super().name_create(name)

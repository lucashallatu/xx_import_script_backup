from odoo import api, fields, models

from .globals import PROGRAM_TYPE_SELECTION


class Edition(models.Model):
    _name = "xx.edition"
    _description = "Edition"
    _parent_store = True
    _order = "sequence, name, id"

    def _default_sequence(self):
        cp = self.search([], limit=1, order="sequence DESC")
        if cp:
            return cp.sequence + 5
        return 10000

    name = fields.Char(required=True, translate=True)
    sequence = fields.Integer(default=_default_sequence, index=True)

    parent_id = fields.Many2one(
        string="Parent Edition",
        comodel_name="xx.edition",
        ondelete="cascade",
        index=True,
    )
    child_ids = fields.One2many(
        string="Child Editions",
        comodel_name="xx.edition",
        inverse_name="parent_id",
    )
    parent_path = fields.Char(index=True)
    parents_and_self = fields.Many2many(
        comodel_name="xx.edition",
        compute="_compute_parents_and_self",
    )
    program_type = fields.Selection(PROGRAM_TYPE_SELECTION, help="Type of study program.")

    @api.depends("parent_path")
    def _compute_parents_and_self(self):
        for cp in self:
            if cp.parent_path:
                cp.parents_and_self = self.env["xx.edition"].browse(
                    [int(p) for p in cp.parent_path.split("/")[:-1]]
                )
            else:
                cp.parents_and_self = cp

    @api.depends("parents_and_self")
    def _compute_display_name(self):
        for cp in self:
            cp.display_name = " / ".join(
                cp.parents_and_self.mapped(lambda cat: cat.name or self.env._("New"))
            )

    @api.constrains("parent_id")
    def check_parent_id(self):
        if self._has_cycle():
            raise ValueError(self.env._("Error! You cannot create recursive editions."))
        if self.parent_id:
            parent = self.parent_id
            if parent.parent_id:
                raise ValueError(
                    self.env._("Error! You cannot create an edition with more than 2 levels.")
                )

    @api.onchange("parent_id")
    def _onchange_parent_id(self):
        if self.parent_id:
            self.program_type = self.parent_id.program_type

    def write(self, vals):
        res = super().write(vals)
        children = self.mapped("child_ids")
        if children and "program_type" in vals:
            children.write({"program_type": vals["program_type"]})
        return res

from odoo import api, fields, models


class ProgramCLassLine(models.Model):
    _name = "xx.program.class.line"
    _description = "Program Class Line"
    _order = "sequence, id"

    name = fields.Text(
        string="Description",
        compute="_compute_name",
        store=True,
        readonly=False,
        required=True,
        precompute=True,
        translate=True,
    )
    sequence = fields.Integer()
    display_type = fields.Selection(
        selection=[
            ("line_section", "Section"),
        ],
        default=False,
    )

    program_project_id = fields.Many2one(
        comodel_name="project.project", string="Program", required=True
    )

    class_project_id = fields.Many2one(
        comodel_name="project.project",
        domain=[("xx_is_class_project", "=", True)],
        string="Class",
        change_default=True,
    )

    xx_show_details = fields.Boolean(string="Show Details", default=True)
    xx_show_section_subtotal = fields.Boolean(
        string="Show Section Subtotal",
        default=True,
        help="Uncheck this if you want to hide the subtotal on section part",
    )
    xx_show_subtotal = fields.Boolean(string="Show Subtotal", default=True)
    xx_show_line_amount = fields.Boolean(string="Show Line Amount", default=True)

    @api.depends("class_project_id")
    def _compute_name(self):
        for line in self:
            if line.class_project_id:
                line.name = line.class_project_id.name

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("display_type", False):
                project = self.env["project.project"].browse(vals["program_project_id"])
                course_project = self.env["project.project"].browse(vals["class_project_id"])
                project.xx_child_ids += course_project
        return super().create(vals_list)

    def write(self, vals):
        for rec in self:
            if not rec.display_type and "class_project_id" in vals:
                project = rec.program_project_id
                project.xx_child_ids = [(3, rec.class_project_id.id), (4, vals["class_project_id"])]
        return super().write(vals)

    def unlink(self):
        for rec in self:
            if not rec.display_type:
                project = rec.program_project_id
                project.xx_child_ids = [
                    (3, rec.class_project_id.id),
                ]
        return super().unlink()

from odoo import api, fields, models


class DocumentsDocument(models.Model):
    _inherit = "documents.document"

    xx_publish_in_portal = fields.Boolean(string="Publish in portal")
    xx_name_no_extension = fields.Char(
        string="Name (no extension)", compute="_compute_xx_name_no_extension"
    )
    xx_folder_name = fields.Char(
        string="Folder name", compute="_compute_xx_folder_name", store=True
    )

    @api.depends("name", "file_extension")
    def _compute_xx_name_no_extension(self):
        for record in self:
            if record.name and record.file_extension:
                # Check if the name ends with the file extension
                if record.name.lower().endswith("." + record.file_extension.lower()):
                    # Remove the extension including the dot
                    record.xx_name_no_extension = record.name[: -len(record.file_extension) - 1]
                else:
                    record.xx_name_no_extension = record.name
            else:
                record.xx_name_no_extension = record.name or ""

    @api.depends("folder_id")
    def _compute_xx_folder_name(self):
        for record in self:
            record.xx_folder_name = record.folder_id.name

    def get_portal_download_url(self):
        self.ensure_one()
        return f"/portal/document/download/{self.id}/{self.access_token}"

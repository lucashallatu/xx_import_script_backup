from operator import itemgetter

from odoo import _, http
from odoo.http import request
from odoo.tools import groupby as groupbyelem

from odoo.addons.portal.controllers.portal import CustomerPortal
from odoo.addons.portal.controllers.portal import pager as portal_pager


class CustomerPortalAdministration(CustomerPortal):
    def _prepare_home_portal_values(self, counters):
        values = super()._prepare_home_portal_values(counters)
        partner = request.env.user.partner_id

        Documents = request.env["documents.document"].sudo()
        if "administration_count" in counters:
            values["administration_count"] = (
                Documents.search_count(self._prepare_administration_domain(partner), limit=1)
                if Documents.has_access("read")
                else 0
            )

        return values

    def _prepare_administration_domain(self, partner):
        return [("partner_id", "=", partner.id), ("xx_publish_in_portal", "=", True)]

    @http.route(["/portal/document/download/<int:res_id>/<string:token>"], type="http", auth="user")
    def documents_content(self, res_id, token, field="raw", as_attachment=None):
        record = (
            request.env["documents.document"]
            .sudo()
            .search([("id", "=", res_id), ("access_token", "=", token)])
        )

        partner = request.env.user.partner_id

        if not record or not record.exists() or record.partner_id.id != partner.id:
            raise request.not_found()

        filename = (
            record.name
            if not record.file_extension or record.name.endswith(f".{record.file_extension}")
            else f"{record.name}.{record.file_extension}"
        )
        return (
            request.env["ir.binary"]
            ._get_stream_from(record, field, filename=filename)
            .get_response(as_attachment)
        )

    @http.route(
        ["/my/administration", "/my/administration/page/<int:page>"],
        type="http",
        auth="user",
        website=True,
    )
    def portal_my_administration(self, page=1, date_begin=None, date_end=None, sortby=None, **kw):
        values = self._prepare_portal_layout_values()
        partner = request.env.user.partner_id
        Documents = request.env["documents.document"].sudo()

        domain = self._prepare_administration_domain(partner)

        searchbar_sortings = {
            "date": {"label": _("Updated on"), "order": "write_date desc"},
            "name": {"label": _("Name"), "order": "name desc"},
        }

        # default sortby order
        if not sortby:
            sortby = "name"
        sort_order = searchbar_sortings[sortby]["order"]

        # not included but following standard practice
        if date_begin and date_end:
            domain += [("create_date", ">", date_begin), ("create_date", "<=", date_end)]

        # group on folder
        groupby_field = "folder_id"
        # field to allow sorting on group
        groupby_order = "xx_folder_name"
        order = f"{groupby_order}, {sort_order}" if groupby_field else sort_order

        # count for pager
        administration_count = Documents.search_count(domain)
        # make pager
        pager = portal_pager(
            url="/my/administration",
            url_args={"date_begin": date_begin, "date_end": date_end, "sortby": sortby},
            total=administration_count,
            page=page,
            step=self._items_per_page,
        )
        # search the count to display, according to the pager data
        administration_documents = Documents.search(
            domain, order=order, limit=self._items_per_page, offset=pager["offset"]
        )

        if not administration_documents:
            grouped_administration_documents = []
        else:
            grouped_administration_documents = [
                Documents.concat(*g)
                for k, g in groupbyelem(administration_documents, itemgetter(groupby_field))
            ]

        values.update(
            {
                "date": date_begin,
                "grouped_administration_documents": grouped_administration_documents,
                "administration_documents": administration_documents.sudo(),
                "page_name": "Administration",
                "pager": pager,
                "default_url": "/my/administration",
                "searchbar_sortings": searchbar_sortings,
                "sortby": sortby,
            }
        )
        return request.render("xx_documents.portal_my_administration", values)

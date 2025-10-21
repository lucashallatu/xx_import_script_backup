from operator import itemgetter

from odoo import _, http
from odoo.exceptions import AccessError, MissingError
from odoo.http import request
from odoo.tools import groupby as groupbyelem

from odoo.addons.portal.controllers.portal import CustomerPortal
from odoo.addons.portal.controllers.portal import pager as portal_pager


class CustomerPortalAdmission(CustomerPortal):
    def _prepare_admission_domain(self, partner):
        return [("partner_id", "=", partner.id), ("xx_is_admission", "=", True)]

    @http.route(
        ["/my/applications", "/my/applications/page/<int:page>"],
        type="http",
        auth="user",
        website=True,
    )
    def portal_my_admissions(
        self, project_id=None, page=1, date_begin=None, date_end=None, sortby=None, **kw
    ):
        values = self._prepare_portal_layout_values()
        partner = request.env.user.partner_id
        partner_can_apply = False

        Admission = request.env["project.task"].sudo()
        project = request.env["project.project"].sudo()

        domain = self._prepare_admission_domain(partner)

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
        groupby_field = "stage_id"
        # field to allow sorting on group
        groupby_order = "name"
        order = f"{groupby_order}, {sort_order}" if groupby_field else sort_order

        # count for pager
        admission_count = Admission.search_count(domain)
        # make pager
        pager = portal_pager(
            url="/my/applications",
            url_args={"date_begin": date_begin, "date_end": date_end, "sortby": sortby},
            total=admission_count,
            page=page,
            step=self._items_per_page,
        )
        # search the count to display, according to the pager data
        admissions = Admission.search(
            domain, order=order, limit=self._items_per_page, offset=pager["offset"]
        )

        if not admissions:
            grouped_admissions = []
        else:
            grouped_admissions = [
                Admission.concat(*g) for k, g in groupbyelem(admissions, itemgetter(groupby_field))
            ]

        if project_id:
            project = project.browse(int(project_id))
            partner_can_apply = (
                partner not in project.task_ids.mapped("partner_id")
                if request.env.user and not request.env.user._is_public()
                else False
            )

        values.update(
            {
                "date": date_begin,
                "grouped_admissions": grouped_admissions,
                "project_admissions": admissions.sudo(),
                "page_name": "applications",
                "pager": pager,
                "default_url": "/my/applications",
                "searchbar_sortings": searchbar_sortings,
                "sortby": sortby,
                "admission_project": project,
                "partner_can_apply": partner_can_apply,
            }
        )
        return request.render("xx_admission.portal_my_admissions", values)

    @http.route(
        ["/my/applications/apply"],
        type="json",
        auth="user",
        website=True,
    )
    def portal_my_admission_apply(self, project_id=None, **kw):
        project = request.env["project.project"].sudo().browse(int(project_id))
        partner = request.env.user.partner_id

        if not project or not project.xx_is_admission:
            return {
                "error": _(
                    "Project ID is invalid. Please contact us at info@antwerpmanagementschool.be"
                )
            }

        request.env["project.task"].sudo().create(
            {
                "project_id": project.id,
                "partner_id": partner.id,
                "xx_is_admission": True,
            }
        )

        return {}

    @http.route(["/my/applications/<int:task_id>"], type="http", auth="public", website=True)
    def portal_my_admission(self, task_id, access_token=None, **kw):
        try:
            admission_sudo = self._document_check_access("project.task", task_id, access_token)
        except (AccessError, MissingError):
            return request.redirect("/my")

        # ensure attachment are accessible with access token inside template
        for attachment in admission_sudo.attachment_ids:
            attachment.generate_access_token()
        values = self._admission_get_page_view_values(admission_sudo, access_token, **kw)
        return request.render("xx_admission.portal_my_admission", values)

    def _admission_get_page_view_values(self, admission, access_token, **kwargs):
        page_name = "application"
        history = "my_admission_history"
        try:
            project_accessible = bool(
                admission.project_id.id
                and self._document_check_access("project.project", admission.project_id.id)
            )
        except (AccessError, MissingError):
            project_accessible = False
        values = {
            "page_name": page_name,
            "admission": admission,
            "user": request.env.user,
            "project_accessible": project_accessible,
            "admission_link_section": [],
            "preview_object": admission,
        }

        values = self._get_page_view_values(
            admission, access_token, values, history, False, **kwargs
        )
        survey_user_inputs = admission.xx_survey_user_input_ids
        values.update(
            {
                "survey_user_inputs": survey_user_inputs
                if survey_user_inputs
                else request.env["survey.user_input"],
            }
        )
        return values

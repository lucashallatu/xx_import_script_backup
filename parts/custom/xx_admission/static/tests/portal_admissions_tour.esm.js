/* @odoo-module */
import {registry} from "@web/core/registry";

registry.category("web_tour.tours").add("test_portal_admissions_1", {
    test: true,
    steps: () => [
        {
            content: "Check the description",
            trigger:
                '.o_portal_wrap .project_description p:contains("Description for Admission Project 2")',
        },
        {
            content: "Check table with applied for applications",
            trigger: '.o_portal_wrap table tbody tr td:contains("Admission Project 1")',
        },
        {
            content: "Apply for new application",
            trigger: ".o_portal_wrap button#admission_apply_button",
            run: "click",
        },
        {
            content: "Open the newly applied for application",
            trigger: ".o_portal_wrap table tbody tr:eq(1) td a",
            run: "click",
        },
        {
            content: "Open survey link to application",
            trigger:
                '.o_portal_wrap #admission_surveys table tr td a:contains("Admission Tags Survey")',
            run: "click",
        },
        {
            content: "Check survey title",
            trigger: '.o_portal h1:contains("Admission Tags Survey")',
        },
    ],
});

registry.category("web_tour.tours").add("test_portal_admissions_2", {
    test: true,
    steps: () => [
        {
            content: "Apply for new application",
            trigger: ".o_portal_wrap button#admission_apply_button",
            run: "click",
        },
        {
            content: "Check for alert",
            trigger:
                'p#admission_apply_alert:contains("Project ID is invalid. Please contact us at info@antwerpmanagementschool.be")',
        },
    ],
});

registry.category("web_tour.tours").add("test_portal_admissions_3", {
    test: true,
    steps: () => [
        {
            content: "Check login screen",
            trigger: "#oe_structure_login_top:not(:visible)",
        },
    ],
});

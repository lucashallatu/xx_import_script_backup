import {registry} from "@web/core/registry";

const tour = {
    url: "/my",
    test: true,
    steps: () => [
        {
            content: "Wait for Administration tile",
            trigger: 'a[href="/my/administration"]',
        },
        {
            content: "Open Administration section",
            trigger: 'a[href="/my/administration"]',
            run: "click",
        },
        {
            content: "Wait for Administration page to load",
            trigger: 'h1:contains("Administration"), body:contains("Administration")',
        },
        {
            content: "Verify the test document is visible",
            trigger: 'table tbody tr td a.download-link:contains("Test Document")',
        },
    ],
};

registry
    .category("web_tour.tours")
    .add("xx_documents_portal_administration_tour", tour);

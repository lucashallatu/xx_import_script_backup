{
    "name": "AMS Documents Customizations",
    "version": "18.0.1.0.0",
    "author": "dynapps",
    "website": "https://www.dynapps.eu",
    "category": "Hidden",
    "license": "LGPL-3",
    "depends": [
        "xx_base",
    ],
    "data": [
        "data/documents_document.xml",
        "views/documents_document_views.xml",
        "views/portal_templates.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "xx_documents/static/src/scss/style.scss",
            "xx_documents/static/src/components/documents_details_panel/*",
        ],
        "web.assets_tests": [
            "xx_documents/static/tests/**",
        ],
    },
    "installable": True,
}

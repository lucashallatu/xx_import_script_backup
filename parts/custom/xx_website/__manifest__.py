{
    "name": "Website Custom AMS blocks",
    "version": "18.0.1.0.0",
    "author": "dynapps",
    "website": "https://www.dynapps.eu",
    "category": "Hidden",
    "license": "LGPL-3",
    "depends": [
        "xx_base",
    ],
    "data": [
        "views/snippets/snippets.xml",
        "views/snippets/s_custom_footer.xml",
        "views/snippets/s_ams_master_brochure.xml",
        "views/snippets/s_ams_master_brochure_v2.xml",
        "views/snippets/s_ams_master_brochure_v3.xml",
        "views/snippets/s_ams_contactperson_overlay.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "xx_website/static/src/scss/styles.scss",
            "xx_website/static/src/js/form_validation.js",
        ],
    },
    "installable": True,
}

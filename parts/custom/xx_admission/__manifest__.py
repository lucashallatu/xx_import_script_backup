{
    "name": "AMS Admission Customizations",
    "version": "18.0.1.0.0",
    "author": "dynapps",
    "website": "https://www.dynapps.eu",
    "category": "Hidden",
    "license": "LGPL-3",
    "depends": [
        "xx_base",
    ],
    "data": [
        "security/ir.model.access.csv",
        "security/survey_security.xml",
        "data/data.xml",
        "views/project_project_views.xml",
        "views/admission_tag_views.xml",
        "views/project_menus.xml",
        "views/project_task_views.xml",
        "views/survey_survey_views.xml",
        "views/survey_user_views.xml",
        "views/survey_question_views.xml",
        "views/portal_templates.xml",
        "views/survey_templates.xml",
    ],
    "demo": ["demo/survey_admission_tags_demo.xml"],
    "assets": {
        "web.assets_frontend": [
            "/xx_admission/static/src/js/admission_apply.esm.js",
        ],
        "web.assets_tests": [
            "/xx_admission/static/tests/*",
        ],
    },
    "installable": True,
}

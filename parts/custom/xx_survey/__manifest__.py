{
    "name": "AMS Survey Customizations",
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
        "views/survey_question.xml",
        "views/survey_user_input_line.xml",
        "templates/survey_template.xml",
        "views/survey_question_binary_type_views.xml",
        "views/survey_survey_views.xml",
    ],
    "assets": {
        "survey.survey_assets": ["xx_survey/static/src/js/survey_form.esm.js"],
    },
    "installable": True,
}

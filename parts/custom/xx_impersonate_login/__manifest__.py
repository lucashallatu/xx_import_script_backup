{
    "name": "AMS Impersonate Login Customizations",
    "version": "18.0.1.0.0",
    "author": "dynapps",
    "website": "https://www.dynapps.eu",
    "category": "Hidden",
    "license": "LGPL-3",
    "depends": [
        "xx_base",
    ],
    "data": [
        "data/user_group.xml",
        "views/templates.xml",
        "views/res_users_views.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "xx_impersonate_login/static/src/scss/style.scss",
        ]
    },
    "installable": True,
}

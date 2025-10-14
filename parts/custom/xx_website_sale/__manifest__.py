{
    "name": "AMS Website Sale Customizations",
    "version": "18.0.1.0.0",
    "author": "dynapps",
    "website": "https://www.dynapps.eu",
    "category": "Hidden",
    "license": "LGPL-3",
    "depends": [
        "xx_base",
    ],
    "data": [
        "views/res_config_settings_views.xml",
        "views/templates.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "xx_website_sale/static/src/js/notification/add_to_cart_notification.xml",
        ],
    },
    "installable": True,
}

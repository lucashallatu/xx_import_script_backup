{
    "name": "AMS Class Project Customizations",
    "version": "18.0.1.0.0",
    "author": "dynapps",
    "website": "https://www.dynapps.eu",
    "category": "Hidden",
    "license": "LGPL-3",
    "depends": [
        "xx_base",
        "xx_sale",  # kept getting an error that xx_order_type was not found on sale.order
    ],
    "data": [
        "security/ir.model.access.csv",
        "data/ir_actions_server.xml",
        "views/edition_views.xml",
        "views/program_views.xml",
        "views/project_project_views.xml",
        "views/project_menus.xml",
        "views/product_views.xml",
        "views/course_overview_views.xml",
    ],
    "installable": True,
}

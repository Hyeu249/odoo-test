{
    "name": "Gay Studio",
    "author": "Gay Studio",
    "website": "www.gay-studio.com",
    "summary": "Gay Studio",
    "depends": ["mail", "website"],
    "data": [
        "security/role.xml",
        "security/rule.xml",
        "security/ir.model.access.csv",
        "data/sequence.xml",
        "wizard/add_sheet.xml",
        "wizard/create_menu.xml",
        "views/menu.xml",
        "views/sheet.xml",
    ],
    "application": True,
    "assets": {
        "web.assets_backend": [
            "studio/static/src/css/**",
            "studio/static/src/js/**",
        ],
    },
}

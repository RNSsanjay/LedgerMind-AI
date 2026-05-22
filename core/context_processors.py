def nav_modules(request):
    return {
        "nav_sections": [
            {
                "label": "Overview",
                "items": [
                    {"label": "Dashboard", "url_name": "dashboard", "icon": "dashboard"},
                ],
            },
            {
                "label": "Finance",
                "items": [
                    {"label": "Accounting", "url_name": "accounting_home", "icon": "accounting"},
                    {"label": "Banking", "url_name": "banking_home", "icon": "banking"},
                    {"label": "GST & Tax", "url_name": "gst_home", "icon": "gst"},
                ],
            },
            {
                "label": "Operations",
                "items": [
                    {"label": "Inventory", "url_name": "inventory_home", "icon": "inventory"},
                    {"label": "Scrap Trading", "url_name": "scrap_home", "icon": "scrap"},
                    {"label": "Documents", "url_name": "documents_home", "icon": "documents"},
                ],
            },
            {
                "label": "Automation",
                "items": [
                    {"label": "Intelligence", "url_name": "ai_hub", "icon": "intelligence"},
                ],
            },
        ],
        "nav_modules": [
            {"label": "Dashboard", "url_name": "dashboard", "icon": "dashboard"},
            {"label": "Accounting", "url_name": "accounting_home", "icon": "accounting"},
            {"label": "Banking", "url_name": "banking_home", "icon": "banking"},
            {"label": "GST & Tax", "url_name": "gst_home", "icon": "gst"},
            {"label": "Inventory", "url_name": "inventory_home", "icon": "inventory"},
            {"label": "Scrap Trading", "url_name": "scrap_home", "icon": "scrap"},
            {"label": "Documents", "url_name": "documents_home", "icon": "documents"},
            {"label": "Intelligence", "url_name": "ai_hub", "icon": "intelligence"},
        ],
    }

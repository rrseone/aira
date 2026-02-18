from apps.aira.models import OptionText, OptionFile


def create_default_options():
    # ---- TEXT OPTIONS ----

    default_texts = {
        # ================= SITE =================
        "site_title": {"value": "Aira", "priority": 1},
        "site_tagline": {"value": "Reusable Apps. Scalable Solutions.", "priority": 2},
        "site_description": {
            "value": (
                "Aira is a modular web application platform built with Python and Django, designed to create multipurpose and reusable apps. It helps developers build scalable, secure, and maintainable web solutions faster."
            ),
            "priority": 3
        },

        # ================= PROJECTS =================
        "projects_title": {"value": "Selected Work.", "priority": 100},
        "projects_subtitle": {"value": "Latest Project Preview", "priority": 100},
        "projects_description": {
            "value": (
                "NYC-based UI/UX designer crafting delightful digital playgrounds. I blend strategy with play to create experiences people actually enjoy."
            ),
            "priority": 100
        },
        "projects_badge": {"value": "CREATIVE PORTFOLIO", "priority": 100},
        "projects_details_link_text": {"value": "EXPLORE PROJECT", "priority": 100},
    }

    for key, data in default_texts.items():
        OptionText.objects.get_or_create(
            key=key,
            defaults={
                "value": data["value"],
                "priority": data["priority"]
            }
        )

    default_files = {
        "site_logo": {"value": "images/logo.png", "Aira": "", "priority": 1},
    }

    for key, filedata in default_files.items():
        OptionFile.objects.get_or_create(
            key=key,
            defaults={
                "file": filedata["value"],
                "caption": filedata.get("caption", "File Caption"),
                "priority": filedata.get("priority", 50),
            }
        )

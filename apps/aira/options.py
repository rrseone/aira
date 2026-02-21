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

        # ================= SERVICES =================
        "services_title": {"value": "My Approach", "priority": 150},
        "services_subtitle": {"value": "My Valuable Services", "priority": 151},
        "services_description": {
            "value": (
                "I believe that design should be more than just pretty pixels. It should tell a story, solve a problem, and leave a lasting impression."
            ),
            "priority": 152
        },
        "services_hero_badge": {"value": "ACCEPTING NEW CHALLENGES", "priority": 170},
        "services_hero_title": {"value": "Ready to craft some digital magic?", "priority": 171},
        "services_hero_description": {
            "value": (
                "Whether it's a bold new startup or a complex enterprise tool, I'll bring the NYC energy and design precision your project deserves."
            ),
            "priority": 172
        },
        "services_hero_contact_label": {"value": "Start a Project", "priority": 175},
        "services_hero_email_label": {"value": "Drop me a line", "priority": 176},

        "services_process_title": {"value": "My Design Process", "priority": 180},
        "services_process_description": {"value": "From the first spark of an idea to the final pixel-perfect launch, here's how I bring magic to life.", "priority": 181},

        # ================= CONTACTS =================
        "contact_title": {"value": "Contact Us", "priority": 400},
        "contact_subtitle": {"value": "Let's Explore With Us", "priority": 401},
        "contact_description": {
            "value": (
                "Redefining enterprise banking with a focus on high-energy data visualization and human-centric flows."
            ),
            "priority": 402
        },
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

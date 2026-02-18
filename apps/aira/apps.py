import os

from django.apps import AppConfig


class AiraConfig(AppConfig):
    name = 'apps.aira'

    def ready(self):
        # Any code here runs ONCE when Django loads this app
        if os.environ.get("RUN_MAIN") != "true":
            return

        from apps.aira.options import create_default_options
        create_default_options()

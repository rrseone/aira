from django.contrib import admin

from apps.services.models import Service, Process


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    pass


@admin.register(Process)
class ProcessAdmin(admin.ModelAdmin):
    pass

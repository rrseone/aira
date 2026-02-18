from django.contrib import admin

from apps.aira.models import OptionText, OptionFile


@admin.register(OptionText)
class OptionTextAdmin(admin.ModelAdmin):
    list_display = ('key', 'value', 'priority')
    list_editable = ('priority', 'value')

    fields = ('key', 'value', 'priority')
    readonly_fields = ('key',)

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(OptionFile)
class OptionFileAdmin(admin.ModelAdmin):
    list_display = ('key', 'caption', 'file', 'priority')
    list_editable = ('priority', 'caption', 'file')

    fields = ('key', 'caption', 'file', 'priority')
    readonly_fields = ('key',)

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

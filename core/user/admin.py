from django.contrib import admin

from core.apiTribunal.validations.validators import _format_rut_bd
# Register your models here.
from core.user.models import User

admin.site.site_header = 'MARCH - Super Administrador'
admin.site.index_title = 'Panel de control'
admin.site.site_title = 'MARCH - ADMIN '


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('name', 'unidad',)
    ordering = ('unidad','first_name')
    list_filter = ('unidad',)
    search_fields = ('first_name','last_name')

    def name(self, obj):
        return f"{obj.first_name} {obj.last_name}"

    def save_model(self, request, obj, form, change):
        obj.username = _format_rut_bd(obj.username)
        super().save_model(request, obj, form, change)


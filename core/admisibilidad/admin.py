from django.contrib import admin

from core.admisibilidad.models import Proveedor

@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ('nro_rit', 'proveedor','user_estado')
    ordering = ('id',)



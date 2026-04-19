from django.contrib import admin
from core.plazo.models import Plazo

# Register your models here.

class PlazoAdmin(admin.ModelAdmin):
    readonly_fields = ('fecha_add', 'fecha_upd')
    list_display = ('rit', 'tipo', 'fecha_ingreso', 'estado')

    fieldsets = (
        ('Estado de Plazo', {
            'fields': ('fecha_add',('estado','fecha_upd')),
        }),
        ('Ingreso de Plazo',{
            'fields': ('rit', ('tipo', 'otro'), ('fecha_ingreso', 'fecha_revision'), 'ingresado_por')
        }),
            ('Revisión de Plazo', {
            'fields': ('fecha_revisada','revisado_por'),
        }),
    )

admin.site.register(Plazo, PlazoAdmin)
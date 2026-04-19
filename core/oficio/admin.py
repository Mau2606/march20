from django.contrib import admin

# Register your models here.
from core.oficio.models import Oficio, OficioJuez


class OficioAdmin(admin.ModelAdmin):
    readonly_fields = ('fecha_ingreso', 'estado')
    list_display = ('numero','rit', 'tribunal', 'fecha_ingreso', 'estado')

admin.site.register(Oficio, OficioAdmin)
admin.site.register(OficioJuez)

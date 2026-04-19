from django.contrib import admin
from core.redes.models import *

# Register your models here.

class RegionAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'lat', 'lng',)

class ProvinciaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'lat', 'lng', 'region')

class ComunaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'lat', 'lng', 'provincia',)

# class InstitucionAdmin(admin.ModelAdmin):
#     list_display = ('nombre', 'rut_sitfa', 'comuna', 'estado')
#
# class InstitucionFonoAdmin(admin.ModelAdmin):
#     list_display = ('fono', 'fono', 'institucion')
#
# class InstitucionEmailAdmin(admin.ModelAdmin):
#     list_display = ('email', 'email', 'institucion')


admin.site.register(Region, RegionAdmin)
admin.site.register(Provincia, ProvinciaAdmin)
admin.site.register(Comuna, ComunaAdmin)
admin.site.register(Institucion)
admin.site.register(Profesional)

# admin.site.register(Institucion, InstitucionAdmin)
# admin.site.register(InstitucionFono, InstitucionFonoAdmin)
# admin.site.register(InstitucionEmail, InstitucionEmailAdmin)

from django.contrib import admin
from core.sala.models.minuta.models import Minuta
from core.sala.models.lectura.models import LecturaFallo
from core.sala.models.asistencia.models import CertificaAsistencia


@admin.register(Minuta)
class MinutaAdmin(admin.ModelAdmin):
      list_display = ('rit', 'parte', 'minuta', 'user_add')



@admin.register(LecturaFallo)
class LecturaFalloAdmin(admin.ModelAdmin):
    readonly_fields = ('fecha_created', 'fecha_updated')
    list_display = ('rit_lectura', 'fecha_veredicto', 'user_juez','fecha_updated', 'estado_lectura' )

    fieldsets = (
        ('Estado registro', {
            'fields': (('estado_lectura', 'fecha_created', 'fecha_updated'),),
        }),
        ('Veredicto', {
            'fields': ('fecha_veredicto', 'sala_veredicto','rit_lectura','user_juez',
                       'lectura_programada', 'hora_programada', 'sala_programada','user_veredicto')
        }),
        ('Lectura', {
            'fields': (('lectura_real','sala_lectura_real'),'user_lectura'),
        }),
    )

@admin.register(CertificaAsistencia)
class CertificaAsistenciaAdmin(admin.ModelAdmin):
    list_display = ('rit_certificado', 'nombres_certificado', 'run_certificado', 'funcionario')

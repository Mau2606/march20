from django.db import models
from django.utils.translation import gettext as _


class OptionsUnidad(models.IntegerChoices):
    CAUSA = 1, _('Causa')
    SALA = 2, _('Sala')
    ATENCION_PUBLICO = 3, _('Atención de Público')
    SERVICIO = 4, _('Servicio')
    CUMPLIMIENTO = 5, _('Cumplimiento')
    ADMINISTRADOR = 6, _('Administrador')
    CONSEJO_TECNICO = 7, _('Consejo Técnico')
    JUECES = 8, _('Jueces')

    __empty__ =_("Seleccione Unidad")
class OptionsCargo(models.IntegerChoices):
    ADM_AUXILIAR = 1, _('Administrativo Auxiliar')
    ADM_TERCERO = 2, _('Administrativo Tercero')
    ADM_SEGUNDO = 3, _('Administrativo Segundo')
    ADM_PRIMERO = 4, _('Administrativo Primero')
    ADM_JEFE = 5, _('Administrativo Jefe')
    JEFE_UNIDAD = 6, _('Jefe de Unidad')
    ADMINISTRADOR = 7, _('Administrador')
    CONSEJERO_TECNICO = 8, _('Consejero Técnico')
    JUEZ = 9, _('Juez')

    __empty__ = _("Seleccione Cargo")














# https://www.tiktok.com/@bteralsa?lang=es
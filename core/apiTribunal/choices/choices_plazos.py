from django.db import models
from django.utils.translation import gettext as _


class OptionsState(models.IntegerChoices):
    PENDIENTE = 1, _('Pendiente')
    REVISADO = 2, _('Revisado')


class OptionsTermType(models.IntegerChoices):
    ART21_1_3 = 1, _('Art. 21 inc 1 ó 3')
    APER_DOM = 2, _('Aper. Domicilio')
    PREVIO = 3, _('Previo a Proveer')
    ADMISIBILIDAD = 4, _('Admisibilidad')
    OTRO = 5, _('Otro')

class OpTipoSala(models.IntegerChoices):
    PIFAX = 1, _('PIFAX')
    CONTENCIOSA = 2, _('Contenciosa')
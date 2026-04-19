from django.db import models
from django.utils.translation import gettext as _

from core.user.models import User


class OpSala(models.IntegerChoices):
    SALA1 = 1, _('Sala 1')
    SALA2 = 2, _('Sala 2')
    SALA3 = 3, _('Sala 3')
    SALA4 = 4, _('Sala 4')
    SALA5 = 5, _('Sala 5')
    SALA6 = 6, _('Sala 6')
    SALA7 = 7, _('Sala 7')
    SALA8 = 8, _('Sala 8')
    SALA9 = 9, _('Sala 9')
    SALA10 = 10, _('Sala 10')

class OpEstadoLectura(models.IntegerChoices):
    NO_LEIDA = 1, _('No Leída')
    PRORROGADO = 2, _('Leída')
    LEIDA = 3, _('Prorrogada')
    ANULADA = 4, _('Anulada')


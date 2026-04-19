from django.db import models
from django.utils.translation import gettext as _

class OpcionesFormaEnvio(models.IntegerChoices):
    EMPTY = 0, _('Sel. forma envío')
    CEDULA = 1, _('CÉDULA')
    PERSONAL = 2, _('PERSONAL')
    EMAIL = 3, _('E-MAIL')
    EXHORTO = 4, _('EXHORTO')
    CARTA = 5, _('CARTA CERTIF.')
    RECEPTOR = 6, _('RECEPTOR PART.')

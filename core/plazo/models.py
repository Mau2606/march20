from datetime import date

from core.apiTribunal.choices.choices_plazos import OptionsState, OptionsTermType
from django.db import models
from django.forms import model_to_dict
from core.user.models import User
from simple_history.models import HistoricalRecords

class Plazo(models.Model):

    rit = models.CharField(max_length=15, verbose_name='RIT')
    tipo = models.IntegerField(choices=OptionsTermType.choices, default=OptionsTermType.ART21_1_3, verbose_name='Plazo')
    otro = models.CharField(max_length=25, verbose_name='Otro Plazo', default='otro', null=True, blank=True)
    ingresado_por = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, verbose_name='Ingresado por')
    fecha_ingreso = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de ingreso')
    estado = models.IntegerField(choices=OptionsState.choices, default=OptionsState.PENDIENTE,  verbose_name='Estado')
    fecha_revision = models.DateField(verbose_name='Revisar el')

    revisado_por = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='user_revisada',  verbose_name='Revisado por')
    fecha_revisada = models.DateField(verbose_name='Fecha Revisada', null=True, blank=True)

    fecha_add = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Creación')
    fecha_upd = models.DateTimeField(auto_now=True, verbose_name='Fecha Ult. Actualización')
    history = HistoricalRecords()

    def __str__(self):
        return f"RIT:{self.rit} Estado:{self.get_estado_display()}"

    def get_estado(self):
        if self.tipo == 5:
            return self.otro
        return self.get_tipo_display()

    def toJson(self):
        item = model_to_dict(self)
        item['ingresado_por'] = self.ingresado_por.toJson()
        item['tipo'] = self.get_estado()
        item['estado'] = self.get_estado_display()
        item['estado_revision'] = self.verificar_fecha_plazo(self.fecha_revision)
        item['fecha_ingreso'] = self.fecha_ingreso.strftime('%d/%m/%Y')
        item['fecha_revision'] = self.fecha_revision.strftime('%d/%m/%Y')
        return item

    def verificar_fecha_plazo(self, fecha):
        hoy = date.today()
        diferencia = fecha - hoy
        ep_diferencia = str(abs(diferencia.days))
        if diferencia.days > 0:
            return {'ep_diferencia': ep_diferencia, 'ep_estado': 'vigente', 'ep_color': 'success'}
        elif diferencia.days == 0:
            return {'ep_diferencia': ep_diferencia, 'ep_estado': 'Revisar', 'ep_color': 'warning'}
        return {'ep_diferencia': ep_diferencia, 'ep_estado': 'Vencido', 'ep_color': 'danger'}

    class Meta:
        verbose_name = 'Plazo'
        verbose_name_plural = 'Plazos'
        ordering = ['fecha_revision']

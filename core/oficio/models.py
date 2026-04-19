from django.core import serializers

from django.db import models
from django.forms import model_to_dict
from simple_history.models import HistoricalRecords

from core.apiTribunal.choices.choices_oficios import OpcionesFormaEnvio
# Create your models here.
from core.apiTribunal.converters.date import DateConvert
from core.redes.models import Institucion
from core.user.models import User


class OficioJuez(models.Model):
    nombres = models.CharField(max_length=100, verbose_name='Nombres (*)')
    apellido1 = models.CharField(max_length=100, verbose_name='Apellido 1 (*)')
    apellido2 = models.CharField(max_length=100, verbose_name='Apellido 2 (*)')
    activo = models.BooleanField(default=True, verbose_name='Activo')
    fecha_created = models.DateTimeField(auto_now_add=True)
    user_created = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True,
                                     related_name='OficioJuez_user_created')
    fecha_updated = models.DateTimeField(auto_now=True, verbose_name='fecha Ult. Actualización')
    user_updated = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True,
                                     related_name='OficioJuez_user_updated')

    def __str__(self):
        return f"{self.nombres} {self.apellido1} {self.apellido2}"

    def toJson(self):
        item = model_to_dict(self, exclude=['fecha_created', 'fecha_updated'])
        item['nombre_completo'] = f"{self.nombres} {self.apellido1} {self.apellido2}"
        item['nombre_corto'] = f"{self.nombres.split(' ')[0]} {self.apellido1}"
        item['siglas'] = f"{self.nombres[0]}{self.apellido1[0]}{self.apellido2[0]}"
        item['user_created'] = self.user_created.toJson()['short_name']
        item['fecha_created'] = self.fecha_created.strftime('%d/%m/%Y')
        item['user_updated'] = self.user_updated.toJson()['short_name']
        item['fecha_updated'] = self.fecha_updated.strftime('%d/%m/%Y')
        return item

    class Meta:
        verbose_name = 'OficioJuez'
        verbose_name_plural = 'OficioJueces'
        ordering = ['-nombres']




class Oficio(models.Model):
    tribunal = models.IntegerField(choices=[(1, "1er. Jdo. de Familia de San Miguel"),
                                            (2, "2do. Jdo. de Familia de San Miguel")], default=1,
                                   verbose_name='Tribunal')
    institucion = models.CharField(max_length=150, verbose_name="Institución")
    rit = models.CharField(max_length=12, verbose_name='RIT')
    numero = models.CharField(max_length=11, verbose_name="Nro.", default='')
    motivo = models.CharField(max_length=150, verbose_name='Motivo')
    fecha_ingreso = models.DateTimeField(auto_now_add=True, editable=False)
    estado = models.IntegerField(choices=[(1, 'Válido'), (2, 'Anulado')], default=1, verbose_name='Estado')
    fecha_estado = models.DateTimeField(auto_now=True, editable=False, null=True, blank=True)
    juez = models.ForeignKey(OficioJuez,
                             default=0, null=True, blank=True, verbose_name='Juez',
                             on_delete=models.SET_NULL)
    forma_envio = models.IntegerField(choices=OpcionesFormaEnvio.choices,
                                      default=0, null=True, blank=True, verbose_name='Forma de Envío')
    user = models.ForeignKey(User, verbose_name='Usuario', null=True, blank=True, on_delete=models.SET_NULL)
    history = HistoricalRecords(related_name='history_ficios')

    def __str__(self):
        return str(self.id)

    def toJson(self):
        item = model_to_dict(self)
        item['tribunal'] = self.get_tribunal_display()
        item['fecha_ingreso'] = DateConvert(self.fecha_ingreso).date_string_display()
        item['hora_ingreso'] = DateConvert(self.fecha_ingreso).date_string_display('%d/%m/%Y %H:%M')
        item['juez'] = '' if self.juez == None else self.juez.toJson()
        item['forma_envio'] = '' if self.forma_envio == None else self.get_forma_envio_display()
        item['estado'] = self.get_estado_display()
        item['user'] = self.user.toJson()
        item['historia'] = self.testHistoryOficio(self.id)
        return item

    def testHistoryOficio(self, id=1):
        obj = Oficio.history.filter(id=id)
        his = serializers.serialize("json", obj)
        return his

    class Meta:
        verbose_name = 'Oficio'
        verbose_name_plural = 'Oficios'
        ordering = ['-id']

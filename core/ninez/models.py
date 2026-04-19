from datetime import datetime, date
import pytz

from django.forms import model_to_dict
from django.utils import timezone

from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

from config import settings
from core.apiTribunal.converters.date import DateConvert


class CausalDerivacion(models.Model):
    causal = models.CharField(max_length=100, verbose_name="Causal")
    estado = models.BooleanField(default=True)

    def __str__(self):
        return self.causal

    def toJson(self):
        item = model_to_dict(self)
        return item

    class Meta:
        verbose_name = 'Causal de Derivación'
        verbose_name_plural = 'Causales de Derivaciones'
        ordering = ['id']


class DerechoVulnerado(models.Model):
    vulneracion = models.CharField(max_length=100, verbose_name="Derecho Vulnerado")
    estado = models.BooleanField(default=True)

    def toJson(self):
        item = model_to_dict(self)
        return item

    def __str__(self):
        return self.vulneracion

    class Meta:
        verbose_name = 'Derecho Vulnerado'
        verbose_name_plural = 'Derechos Vulnerados'
        ordering = ['id']


class ObjetivoGeneral(models.Model):
    objetivo = models.CharField(max_length=100, verbose_name="Objetivo General")
    estado = models.BooleanField(default=True)

    def toJson(self):
        item = model_to_dict(self)
        return item

    def __str__(self):
        return self.objetivo

    class Meta:
        verbose_name = 'Objetivo General'
        verbose_name_plural = 'Objetivos Generales'
        ordering = ['id']


class CondicionIndividual(models.Model):
    condicion = models.CharField(max_length=100, verbose_name="Condición Individual")
    estado = models.BooleanField(default=True)

    def __str__(self):
        return self.condicion

    def toJson(self):
        item = model_to_dict(self)
        return item

    class Meta:
        verbose_name = 'Condición Individual'
        verbose_name_plural = 'Condiciones Individuales'
        ordering = ['id']


class Derivacion(models.Model):
    rit = models.CharField(max_length=15, verbose_name='RIT')
    tipo_documento = models.IntegerField(choices=[(1, 'Audiencia'), (2, 'Resolución')], default=1,
                                         verbose_name='Tipo de documento')
    fecha_documento = models.DateField(verbose_name='Fecha de Aud. o Reso')
    nna = models.CharField(max_length=50, verbose_name='Niño, Niña o Adolescente')  # todos o nombre de pila del niño
    linea_accion = models.IntegerField(
        choices=[('', 'Seleccionar'), (1, "Residencial"), (2, "Ambulatorio"), (3, "FAE")],
        verbose_name="Línea de Acción")
    tipo_programa = models.IntegerField(
        choices=[('', 'Seleccionar'), (1, "PRM"), (2, "PPF"), (3, "PAD"), (3, "PAS")], null=True, blank=True,
        verbose_name="Tipo de Programa",
    )
    sugerencia = models.CharField(max_length=100, default='', null=True, blank=True, verbose_name="Institución Sugerida")
    causales = models.ManyToManyField(CausalDerivacion, related_name='causales', verbose_name="Causales de derivación")

    derechos_vulnerados = models.ManyToManyField(DerechoVulnerado, related_name='vulneraciones',
                                                 verbose_name="Derechos Vulnerados")
    objetivos_generales = models.ManyToManyField(ObjetivoGeneral, related_name='objetivos',
                                                 verbose_name="Objetivos Generales")
    objetivos_medida = models.TextField(max_length=1050, blank=True, verbose_name='Objetivos de la Medida')
    condiciones_individuales = models.ManyToManyField(CondicionIndividual, related_name='condiciones', blank=True)
    complejidad = models.IntegerField(choices=[('', 'Seleccionar'), (1, 'Alta'), (2, 'Medio'), (3, 'Simple')],
                                      verbose_name='Complejidad')
    plazo_intervencion = models.PositiveIntegerField(default=6,
                                                     null=True,
                                                     validators=[MinValueValidator(1), MaxValueValidator(24)])
    plazo_informe = models.PositiveIntegerField(default=3,
                                                null=True, validators=[MinValueValidator(1), MaxValueValidator(6)])
    articulo_80bis = models.BooleanField(default=False, verbose_name="Art. 80 bis Ley 19.968")

    user_ct = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name="Consejero Técnico", on_delete=models.SET_NULL,
                                null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Creación')
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name='Fecha Ult. Actualización')

    def __str__(self):
        return self.rit

    def toJson(self):
        item = model_to_dict(self)
        item['fecha_documento'] = {'iso': DateConvert(self.fecha_documento).date_string_display('%Y-%m-%d'),
                                   'human': DateConvert(self.fecha_documento).date_string_display('%d-%m-%Y')}
        item['fecha_creacion'] = {'iso': DateConvert(self.fecha_creacion).date_string_display('%Y-%m-%d'),
                                  'human': DateConvert(self.fecha_creacion).date_string_display('%d-%m-%Y')}
        item['fecha_actualizacion'] = {
            'iso': DateConvert(self.fecha_actualizacion).date_string_display('%Y-%m-%d %H:%M'),
            'human': DateConvert(self.fecha_actualizacion).date_string_display('%d-%m-%Y %H:%M')}
        item['tipo_documento'] = self.get_tipo_documento_display()
        item['linea_accion'] = self.get_linea_accion_display()
        item[
            'tipo_programa'] = self.get_tipo_programa_display() if self.get_tipo_programa_display() != None else 'No aplica'
        item['complejidad'] = self.get_complejidad_display()
        item[
            'plazo_intervencion'] = f"{self.plazo_intervencion} meses" if self.plazo_intervencion > 1 else f"{self.plazo_intervencion} mes"
        item['plazo_informe'] = f"{self.plazo_informe} meses" if self.plazo_informe > 1 else f"{self.plazo_informe} mes"
        item['articulo_80bis'] = "SI" if self.articulo_80bis else "NO"
        item['user_ct'] = self.user_ct.toJson()
        item['causales'] = [{'id': c.id, 'causal': c.causal} for c in self.causales.all()]
        item['derechos_vulnerados'] = [{'id': v.id, 'causal': v.vulneracion} for v in self.derechos_vulnerados.all()]
        item['objetivos_generales'] = [{'id': o.id, 'causal': o.objetivo} for o in self.objetivos_generales.all()]
        item['condiciones_individuales'] = [{'id': c.id, 'causal': c.condicion} for c in
                                            self.condiciones_individuales.all()]
        return item

    class Meta:
        verbose_name = 'Derivacion'
        verbose_name_plural = 'Derivaciones'
        ordering = ['id']

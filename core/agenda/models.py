import datetime

from django.core import serializers
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.forms import model_to_dict
from multiselectfield import MultiSelectField
from simple_history.models import HistoricalRecords

from config import settings
from core.apiTribunal.choices.choices import tiposAudiencias, complejidadJuicio, tiposClasificacion
from core.apiTribunal.converters.date import DateConvert
from core.apiTribunal.validations.validators import letras_rit
from core.user.models import User


class Criterio(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    tipo = models.PositiveSmallIntegerField(
        choices=[('', 'Seleccionar'), (1, 'CONTENCIOSA'), (2, 'PIFAX'), (3, 'MIXTA')], verbose_name='Tipo Criterio')
    creado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.get_tipo_display()} - {self.nombre}"

    def toJson(self):
        item = model_to_dict(self)
        item['tipo'] = self.get_tipo_display()
        item['creado_por'] = self.creado_por.toJson()
        item['fecha_creacion'] = {'iso': DateConvert(self.fecha_creacion).date_string_display('%Y-%m-%d'),
                                  'human': DateConvert(self.fecha_creacion).date_string_display('%d-%m-%Y')}
        item['cant_audiencias'] = Bloque.objects.filter(criterio=self.id).count()
        item['bloques'] = serializers.serialize("json", Bloque.objects.filter(criterio=self.id))
        # item['bloques'] = [b.toJson() for b in Bloque.objects.filter(criterio=self.id)]
        # item['bloques'] = [i.toJson() for i in self.bloque_set.filter(criterio=self.id)]

        return item

    class Meta:
        verbose_name = 'Criterio'
        verbose_name_plural = 'Criterios'
        ordering = ['tipo', 'nombre']


class Bloque(models.Model):
    criterio = models.ForeignKey(Criterio, on_delete=models.CASCADE, verbose_name='Criterio')
    hora_inicio = models.TimeField(verbose_name='Hora')
    nro_bloques = models.PositiveSmallIntegerField(verbose_name='Nro. de Bloques',
                                                   validators=[MinValueValidator(1), MaxValueValidator(32)], default=1)
    tipos_audiencias = MultiSelectField(choices=tiposAudiencias(), min_choices=1, verbose_name="Tipos de Audiencias",
                                        help_text="Para reordenar las opciones, arrastre la opción a la posición deseada")
    letras_rit = MultiSelectField(choices=letras_rit(), min_choices=1, verbose_name="tipos de letras",
                                  help_text="Para reordenar las opciones, arrastre la opción a la posición deseada")

    complejidad_juicio = MultiSelectField(choices=complejidadJuicio(), min_choices=1,
                                          verbose_name="Complejidad de Juicio",
                                          help_text="Para reordenar las opciones, arrastre la opción a la posición deseada")
    clasificacion = MultiSelectField(choices=tiposClasificacion(), min_choices=1, verbose_name="Clasificación",
                                     help_text="Para reordenar las opciones, arrastre la opción a la posición deseada")

    def __str__(self):
        return f"Nombre:{self.criterio} - {self.hora_inicio.strftime('%H:%M')}"

    def toJson(self):
        item = model_to_dict(self)
        item['criterio'] = self.criterio.toJson()
        item['hora_inicio'] = self.hora_inicio.strftime('%H:%M')

        return item

    class Meta:
        verbose_name = 'Bloque'
        verbose_name_plural = 'Bloques'
        ordering = ['criterio', 'hora_inicio']


class Agenda(models.Model):
    sala = models.PositiveSmallIntegerField(verbose_name='Sala', blank=True, null=True,
                                            validators=[MinValueValidator(1), MaxValueValidator(10)])
    fecha_audiencia = models.DateField(verbose_name='Fecha de Aud.')
    hora_inicial = models.TimeField(verbose_name='Hora')
    cantidad_bloques = models.PositiveSmallIntegerField(verbose_name='Nro. de Bloques',
                                                        validators=[MinValueValidator(1), MaxValueValidator(32)])
    rit = models.CharField(max_length=12, verbose_name="RIT", blank=True, null=True)
    tipo_audiencia_prog = models.PositiveSmallIntegerField(verbose_name='Tipo de Audiencia',
                                                           choices=[(1, 'Preparatoria'), (2, 'Juicio'), (3, 'Especial'),
                                                                    (4, 'Revisión'), (5, 'Radicada')], blank=True,
                                                           null=True)
    estado_bloque = models.PositiveSmallIntegerField(
        choices=[(1, 'Disponible'), (2, 'Reservado'), (3, 'Asignado'), (4, 'Bloqueado')],
        verbose_name='Estado', default=1)
    juez_radicado = models.ForeignKey(User, verbose_name='Juez', null=True, blank=True, related_name='juez_radicado',
                                      on_delete=models.SET_NULL)
    ct_radicado = models.ForeignKey(User, verbose_name='C.T.', null=True, blank=True, related_name='ct_radicado',
                                    on_delete=models.SET_NULL)
    ip_registro = models.GenericIPAddressField(null=True, blank=True)
    # criterios
    tipo_sala = models.PositiveSmallIntegerField(choices=[(1, 'PIFAX'), (2, 'Contenciosa'), (3, 'Mixta')], default=3,
                                                 verbose_name="Tipo Sala", blank=True, null=True)
    letras_rit = MultiSelectField(choices=letras_rit(), min_choices=1, verbose_name="tipos de letras")
    tipos_audiencias = MultiSelectField(choices=tiposAudiencias(), min_choices=1, verbose_name="Tipos de Audiencias")
    complejidad_juicio = MultiSelectField(choices=complejidadJuicio(), min_choices=1,
                                          verbose_name="Complejidad de Juicio")
    clasificacion = MultiSelectField(choices=tiposClasificacion(), min_choices=1, verbose_name="Clasificación")

    criterios_solicitud = models.CharField(max_length=100, verbose_name='Solicitud', blank=True, null=True)

    user_creation = models.ForeignKey(User, verbose_name='Usuario', null=True, blank=True, related_name='user_creation',
                                      on_delete=models.SET_NULL)
    date_creation = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    user_updated = models.ForeignKey(User, verbose_name='Usuario', null=True, blank=True, related_name='user_updated',
                                     on_delete=models.SET_NULL)
    date_updated = models.DateTimeField(auto_now=True, null=True, blank=True)

    history = HistoricalRecords()

    def __str__(self):
        return f"RIT:{self.rit} - Hora: {self.hora_inicial.strftime('%H:%M')} - Estado: {self.get_estado_bloque_display()}"

    def toJson(self):
        item = model_to_dict(self)
        item['hora_inicial'] = self.hora_inicial.strftime('%H:%M')
        item['estado_bloque'] = self.get_estado_bloque_display()
        item['tipo_sala'] = self.get_tipo_sala_display()
        item['tipo_audiencia_prog'] = self.get_tipo_audiencia_prog_display()
        item['user_creation'] = self.user_creation.toJson()
        item['user_updated'] = self.user_updated.toJson() if self.user_updated != None else {'short_name': ''}
        item['historia'] = self.toJsonHistory(self.id)
        return item

    def toJsonHistory(self, id):
        datos = []
        for i in Agenda.history.filter(id=id):
            dic = {}
            dic['id'] = i.id
            dic['history_id'] = i.history_id
            dic['sala'] = i.sala
            dic['fecha_audiencia'] = i.fecha_audiencia.strftime("%d-%m-%Y")
            dic['hora'] = i.hora_inicial.strftime("%H:%M")
            dic['rit'] = '' if i.rit == None else i.rit
            dic['tipo_audiencia'] ='' if i.tipo_audiencia_prog == None else i.tipo_audiencia_prog
            dic['estado'] = i.get_estado_bloque_display()
            dic['history_date'] = i.history_date.strftime("%d-%m-%Y %H:%M:%S")
            dic['user'] = User.objects.get(pk=i.history_user_id).shortName()
            dic['ip'] = i.ip_registro if i.ip_registro != None else ''
            dic['juez_radicado'] = i.juez_radicado_id.shortName() if i.juez_radicado_id != None else ''
            dic['ct_radicado'] = i.ct_radicado_id.shortName() if i.ct_radicado_id != None else ''

            datos.append(dic)
        #print(datos)
        # his = serializers.serialize("json", obj)
        # print(his)
        return datos

    class Meta:
        verbose_name = 'Agenda'
        verbose_name_plural = 'Agendas'
        ordering = ['sala', 'hora_inicial']

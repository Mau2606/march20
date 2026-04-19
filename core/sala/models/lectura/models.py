import datetime
from datetime import date, timedelta

from django.db import models
from django.forms import model_to_dict
from simple_history.models import HistoricalRecords

from core.apiTribunal.choices.choices_lecturas import OpEstadoLectura
from core.apiTribunal.choices.choices_lecturas import OpSala
from core.apiTribunal.converters.date import DateConvert
from core.user.models import User


class LecturaFallo(models.Model):
    rit_lectura = models.CharField(max_length=15, verbose_name='RIT')
    fecha_veredicto = models.DateField(verbose_name='Fecha de Veredicto')
    sala_veredicto = models.PositiveIntegerField(choices=OpSala.choices, default=OpSala.SALA1,
                                                 verbose_name="Sala de Veredicto")
    lectura_programada = models.DateField(verbose_name='Fecha de lectura programada')
    hora_programada = models.TimeField(verbose_name='Hora de lectura programada', default='14:00', null=True,
                                       blank=True)
    sala_programada = models.PositiveIntegerField(choices=OpSala.choices, default=OpSala.SALA1, null=True, blank=True,
                                                  verbose_name="Sala de Lectura Programada")
    user_juez = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name="juez",
                                  verbose_name='Juez')
    user_veredicto = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL,
                                       related_name="user_veredicto", verbose_name='Acta Veredicto')

    lectura_real = models.DateField(null=True, blank=True, verbose_name='Fecha Lectura')
    sala_lectura_real = models.PositiveIntegerField(choices=OpSala.choices, default=OpSala.SALA1, null=True, blank=True,
                                                    verbose_name="Sala de Lectura")
    user_lectura = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL,
                                     related_name="user_lectura",
                                     verbose_name='Acta Lectura')

    estado_lectura = models.PositiveIntegerField(choices=OpEstadoLectura.choices, default=OpEstadoLectura.NO_LEIDA,
                                                 verbose_name="Estado de Lectura")
    fecha_created = models.DateTimeField(auto_now_add=True)
    fecha_updated = models.DateTimeField(auto_now=True, verbose_name='fecha Ult. Actualización')
    history = HistoricalRecords()

    def __str__(self):
        return self.rit_lectura

    def toJson(self):
        item = model_to_dict(self)
        item['estado_lectura'] = self._estadoLectura(self.estado_lectura)
        item['fecha_veredicto'] = DateConvert(self.fecha_veredicto).date_string_display('%Y/%m/%d')
        item['sala_veredicto'] = self.get_sala_veredicto_display()
        item['lectura_programada'] = DateConvert(self.lectura_programada).date_string_display('%Y/%m/%d')
        item['sala_programada'] = self.get_sala_programada_display()
        item['user_juez'] = self.user_juez.toJson()
        item['user_veredicto'] = self.user_veredicto.toJson()
        item['lectura_real'] = None if not self.lectura_real else DateConvert(self.fecha_created).date_string_display(
            '%Y/%m/%d')
        item['user_lectura'] = None if not self.user_lectura else self.user_lectura.toJson()
        item['fecha_created'] = DateConvert(self.fecha_created).date_string_display('%Y/%m/%d')
        item['fecha_updated'] = DateConvert(self.fecha_updated).date_string_display('%Y/%m/%d')
        item['historia'] = self.toJsonHistory(self.id)
        return item

    def toJsonHistory(self, id):
        datos = []
        for i in LecturaFallo.history.filter(id=id):
            dic = {}
            dic['id'] = i.id
            dic['history_id'] = i.history_id
            dic['estado'] = self._estadoLectura(i.estado_lectura)
            dic['user'] = User.objects.get(pk=i.history_user_id).shortName()
            dic['history_date'] = i.history_date.strftime("%d-%m-%Y %H:%M:%S")
            datos.append(dic)
        return datos

    def lecturaSemanal(self, hoy=date.today()):
        lecturas, fechas = [], []
        dias = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes']

        for i in range(0, 5):
            fechas.append({
                'fecha': hoy + timedelta(i - hoy.weekday()),
            })

        for i in range(0, 5):
            lecturas.append({
                'dia': f'{dias[i]}',
                'fecha': DateConvert(hoy + timedelta(i - hoy.weekday())).date_string_display(),
                'datos': [],

            })

        for i in range(len(fechas)):
            data_aux = LecturaFallo.objects.filter(lectura_programada=fechas[i]['fecha'])
            lecturas[i]['datos'] = self._datos_lectura(data_aux)

        return lecturas

    def _datos_lectura(self, datos):
        list_datos = []
        if len(datos) > 0:
            for lectura in datos:
                list_datos.append({
                    'fecha_lectura': DateConvert(lectura.lectura_programada).date_string_display(),
                    'rit': lectura.rit_lectura,
                    'hora': DateConvert(lectura.hora_programada).time_string_display(),
                    'sala': lectura.sala_programada,
                    'juez': lectura.user_juez.shortName(),
                    'estado': self._estadoLectura(lectura.estado_lectura),
                    'id': lectura.id
                })
        return list_datos

    def _estadoLectura(self, estado):
        if (estado == 1):
            return {'estado': 'No Leído', 'color': 'text-danger'}
        if (estado == 2):
            return {'estado': 'Leído', 'color': 'text-success'}
        if (estado == 3):
            return {'estado': 'Prorrogado', 'color': 'text-info'}
        if (estado == 4):
            return {'estado': 'Anulado', 'color': 'text-warning'}

    class Meta:
        verbose_name = 'Lectura'
        verbose_name_plural = 'Lecturas'
        ordering = ['lectura_programada']

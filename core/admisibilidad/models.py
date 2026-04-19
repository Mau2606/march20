from django.db import models
from django.forms import model_to_dict
from simple_history.models import HistoricalRecords

from config import settings
from core.user.models import User

# Create your models here.

INGRESOS = [(1, "OJV"), (2, "INCOMPETENCIA"), (3, "MANUAL")]
PUIG = [(1, "ALTO"), (2, "MEDIO"), (3, "BAJO"), (4, "N/A")]
ESTADOS = [(1, "Ingresado"), (2, "Derivado a Juez"), (3, "Derivado a C. T."),
           (5, "Derivado a J.Causa"), (6, "Derivado a Proveedor")]


class Sugerencia(models.Model):
    sugerencia = models.CharField(max_length=50, unique=True, verbose_name='Sugerencia')
    estado = models.BooleanField(default=True, verbose_name='Estado')

    def __str__(self):
        return self.sugerencia

    class Meta:
        verbose_name = 'Sugerencia'
        verbose_name_plural = 'Sugerencias'


class Admisibilidad(models.Model):
    rit = models.CharField(max_length=12, unique=True, verbose_name='RIT',
                           help_text='',
                           error_messages={
                               'unique': "Ya existe el RIT",
                           },
                           )
    forma_ingreso = models.PositiveSmallIntegerField(choices=INGRESOS, default=1, verbose_name='Forma de Ingreso')
    evaluacion_puig = models.PositiveSmallIntegerField(choices=PUIG, default=4, verbose_name='PUIG')
    notas_publico = models.CharField(max_length=500, null=True, blank=True, verbose_name='Observaciones',
                                     help_text='Opcional.', )
    juez = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                             related_name='userJuezAdm',
                             verbose_name='Juez')
    indicaciones_juez = models.CharField(max_length=500, null=True, blank=True,
                                         verbose_name='Instrucciones para proveído',
                                         help_text='500 carácteres máximo', )
    ct = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
                           related_name='userCtAdm',
                           verbose_name='Consejer@ Técnic@')
    sugerencias = models.ForeignKey(Sugerencia, on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name='admSugerencia',
                                    verbose_name='Sugerencia C.T.')
    proveedor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
                                  related_name='userProveedorAdm',
                                  verbose_name='Proveedor')
    prioridad = models.BooleanField(choices=[(False, 'NO'), (True, 'SI')], default=False, null=True, blank=True,
                                    verbose_name='Prioridad')
    proveido = models.BooleanField(default=False, verbose_name='Proveído')

    estado_adm = models.PositiveSmallIntegerField(choices=ESTADOS, default=1, verbose_name='Estado admisibilidad')
    estado_user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True,
                                    related_name='userEstado',
                                    verbose_name='Usuario')
    date_add = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Creación')
    date_upd = models.DateTimeField(auto_now=True, verbose_name='Fecha Ult. Actualización')
    history = HistoricalRecords()

    def __str__(self):
        return self.rit

    def toJson(self):
        item = model_to_dict(self)
        item['forma_ingreso'] = {'id': self.forma_ingreso, 'nombre': self.get_forma_ingreso_display()}
        item['evaluacion_puig'] = {'id': self.evaluacion_puig, 'nombre': self.get_evaluacion_puig_display()}
        item['notas_publico'] = 'Sin observaciones' if self.notas_publico == None else self.notas_publico
        item['juez'] = self.juez.toJson() if not self.juez == None else ''
        item['ct'] = self.ct.toJson() if not self.ct == None else ''
        item['proveedor'] = self.proveedor.toJson() if not self.proveedor == None else ''
        item['estado_adm'] = {'id': self.estado_adm, 'nombre': self.get_estado_adm_display()}
        item['estado_user'] = self.estado_user.toJson()
        item['prioridad'] = 'Alta' if self.prioridad == True else 'Normal'
        item['proveido'] = 'Realizado' if self.proveido == True else 'Pendiente'
        item['date_add'] = self.date_add.strftime('%Y/%m/%d %H:%M')
        item['date_upd'] = self.date_upd.strftime('%Y/%m/%d %H:%M')
        return item

    def historialJson(self, id):
        datos = []
        for i in Admisibilidad.history.filter(id=id):
            dic = {}
            dic['history_id'] = i.history_id
            dic['id'] = i.id
            dic['rit'] = i.rit
            dic['forma_ingreso'] = {'id': i.forma_ingreso, 'nombre': i.get_forma_ingreso_display()}
            dic['evaluacion_puig'] = {'id': i.evaluacion_puig, 'nombre': i.get_evaluacion_puig_display()}
            dic['notas_publico'] = i.notas_publico
            dic['indicaciones_juez'] = i.indicaciones_juez
            dic['estado_adm'] = {'id': i.estado_adm, 'nombre': i.get_estado_adm_display()}
            dic['date_add'] = i.date_add.strftime('%d/%m/%Y %H:%M')
            dic['date_upd'] = i.date_upd.strftime('%d/%m/%Y %H:%M')
            dic['juez'] = i.juez.toJson() if not i.juez == None else ''
            dic['ct'] = i.ct.toJson() if not i.ct == None else ''
            dic['proveedor'] = i.proveedor.toJson() if not i.proveedor == None else ''
            dic['proveido'] = 'Pendiente' if i.proveido == False else 'Realizada'
            dic['prioridad'] = 'Normal' if i.proveido == False else 'Alta'
            dic['estado_user'] = i.estado_user.toJson()
            #
            datos.append(dic)
        return datos

    class Meta:
        verbose_name = 'Admisibilidad'
        verbose_name_plural = 'Admisibilidades'
        ordering = ['id']


class Proveedor(models.Model):
    nro_rit = models.IntegerField(unique=True, verbose_name='Nro. RIT')
    proveedor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True,
                                  related_name="userProveedor")
    user_estado = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
                                    related_name="userProEstado")
    date_add = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Creación')
    date_upd = models.DateTimeField(auto_now=True, verbose_name='Fecha Ult. Actualización')
    history = HistoricalRecords()

    def __str__(self):
        return f"{self.nro_rit} {self.proveedor}"

    def toJson(self):
        item = model_to_dict(self)
        item[' nro_rit'] = self.nro_rit
        item['proveedor'] = self.proveedor_id
        item['estado_user'] = self.user_estado_id
        item['date_add'] = self.date_add.strftime('%d/%m/%Y %H:%M')
        item['date_upd'] = self.date_upd.strftime('%d/%m/%Y %H:%M')

    class Meta:
        verbose_name = 'Proveedor'
        verbose_name_plural = 'Proveedores'
        ordering = ['id']

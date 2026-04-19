from datetime import datetime

from django.db import models
from django.forms import model_to_dict
from django.template.defaultfilters import date
from config import settings

from core.user.models import User


class IngresoMinimo(models.Model):
    immr = models.PositiveIntegerField(verbose_name='Valor Ingreso Mínimo', unique=True)
    desde = models.DateField(verbose_name='Fecha de Inicio', null=False, blank=False)
    hasta = models.DateField(verbose_name='Fecha de Fin', null=False, blank=False)
    usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Usuario')
    date_created = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de registro')
    date_updated = models.DateTimeField(auto_now=True, verbose_name='Fecha últ actual.')

    @property
    def periodo(self):
        desde = date(self.desde, 'F') + " de " + self.desde.strftime('%Y')
        hasta = date(self.hasta, 'F') + " de " + self.hasta.strftime('%Y')
        return desde + " - " + hasta

    def __str__(self):
         return str(self.immr)

    def selIngreso(self):
        d_list = []
        data = IngresoMinimo.objects.all().values_list('immr', 'desde', 'hasta')
        for d in data:
            per = date(d[1], 'F') + " de " + d[1].strftime('%Y') \
                  + " / " + date(d[2], 'F') + " de " + d[2].strftime('%Y')
            d_list.append({
                'imrm': d[0], 'periodo': per, 'desde': d[1].strftime('%Y/%m/%d'), 'hasta': d[2].strftime('%Y/%m/%d')
            })

        return d_list


    class Meta:
        verbose_name = 'IngresoMinimo'
        verbose_name_plural = 'IngresosMinimos'
        ordering = ['-id']

class UTM(models.Model):
    utm = models.PositiveIntegerField(verbose_name='Unidad Tributaria Mensual', unique=True)
    fecha = models.DateField(verbose_name='Mes / Año', unique=True)
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Usuario')
    date_created = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de registro')
    date_updated = models.DateTimeField(auto_now=True, verbose_name='Fecha últ actual.')

    def __str__(self):
         return str(self.utm) + date(self.fecha, 'F') + " / " + self.fecha.strftime('%Y')

    @property
    def periodo(self):
        mes = date(self.fecha, 'F') + " / " + self.fecha.strftime('%Y')
        return mes

    def fechas(self):
        year_date = []
        for f in UTM.objects.all():
             year_date.append(f.fecha.year)
        year_date = set(year_date)
        return year_date




    def toJson(self):
        item = model_to_dict(self)
        return item

    class Meta:
        verbose_name = 'UTM'
        verbose_name_plural = 'UTMs'
        ordering = ['id']

class CompetenciaFamilia(models.Model):

    name = models.CharField(max_length=100, verbose_name='Juzgado')
    comunas = models.CharField(max_length=300, verbose_name='Competencia Territorial')

    def toJson(self):
        item = model_to_dict(self)
        return item

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Competencia de Familia"
        verbose_name_plural = "Compentencias de Familia"
        ordering = ['id']
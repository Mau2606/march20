from django.db import models
from django.forms import model_to_dict

from core.apiTribunal.converters.date import DateConvert
from core.apiTribunal.validations.validators import validate_rut
from core.user.models import User

class CertificaAsistencia(models.Model):
    run_certificado = models.CharField(
        verbose_name='RUN de solicitante',
        max_length=12,
        help_text='Ingrese su RUN sin puntos y con DV',
    )
    nombres_certificado = models.CharField(max_length=200, verbose_name='Nombre completo ')
    rit_certificado = models.CharField(max_length=15, verbose_name='RIT')
    hora_retiro = models.TimeField(verbose_name='Hora de retiro')
    presentado = models.PositiveIntegerField(
                                choices=[('','Elija opción'),(1,'Lugar de estudio'),(2,'Lugar de trabajo'),(3,'otro')],
                                verbose_name="Para ser presentado en"
    )
    otro = models.CharField(max_length=200, default='otro', verbose_name='Nombre institución')
    fecha_add = models.DateTimeField(auto_now_add=True)
    fecha_upd = models.DateTimeField(auto_now=True, verbose_name='fecha Ult. Actualización')
    funcionario = models.ForeignKey(User, on_delete=models.SET_NULL,  null=True,
                                     related_name="user_certificado",
                                     verbose_name='Emitido por')


    def __str__(self):
        return self.nombres_certificado

    def toJson(self):
        item = model_to_dict(self)
        item['run_certificado'] = self.run_certificado
        item['nombres_certificado'] = self.nombres_certificado
        item['rit_certificado'] = self.rit_certificado
        item['presentado'] = self.get_presentado_display() if self.presentado != 3 else self.otro
        item['fecha_add'] = self.fecha_add.strftime('%Y/%m/%d %H:%M')
        item['fecha_upd'] = self.fecha_upd.strftime('%Y/%m/%d %H:%M')
        item['funcionario'] = self.funcionario.toJson()
        return item

    class Meta:
        verbose_name = 'Asistencia'
        verbose_name_plural = 'Asistencias'
        ordering = ['-id']

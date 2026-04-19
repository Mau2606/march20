import datetime
import os
import uuid

from django.core import validators
from django.core.exceptions import ValidationError
from django.db import models
from django.forms import model_to_dict

from core.user.models import User
from config.settings import MEDIA_URL
from core.apiTribunal.converters.date import DateConvert

def file_size(value): # add this to some file where you can import it from
    limit = 5242880
    if value.size > limit:
        raise ValidationError('El tamaño del archivo no puede exceder los 5 MB.  ')

def get_file_path(instance, filename):
    hoy = datetime.datetime.today()
    Y = hoy.strftime("%Y")
    m = hoy.strftime("%m")
    ext = filename.split('.')[-1]
    carpeta="minutas//{}//{}" .format(Y,m)
    print(carpeta)
    filename_start = filename.replace('.'+ext,'')
    filename = "%s__%s.%s" % (filename_start,uuid.uuid4(), ext)
    return os.path.join(carpeta, filename)


class Minuta(models.Model):
    rit = models.CharField(max_length=12, verbose_name="RIT")
    parte = models.PositiveSmallIntegerField(choices=[('', 'Seleccionar'),
                                                      (1,'Demandante'), (2,'Denunciante'), (3,'Requirente'),
                                                      (4, 'Demandada'), (5, 'Denunciada'), (6, 'Requerida'),
                                                      (7,'Tercero')
                                                      ],
                                             verbose_name='Parte')
    observacion = models.CharField(max_length=100, null=True, blank=True, verbose_name="observacion")
    minuta = models.FileField(upload_to=get_file_path, blank=True, null=True,
                              validators=[
        validators.FileExtensionValidator(['pdf','doc','docx'], message='el archivo debe tener extensión PDF, DOC, DOCX'),
        file_size],
                             help_text='Archivos formato Word(.doc y .docx) y PDF de máximo 5MB'
        )
    estado = models.PositiveSmallIntegerField(choices=[(1,'Vigente'),(2, 'Arhivada')], default=1)
    fecha_estado = models.DateTimeField(auto_now=True)
    user_add = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True)
    creado_el = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.rit} - {self.get_parte_display()}"

    def toJson(self):
        item = model_to_dict(self)
        item['parte'] = self.get_parte_display()
        item['minuta'] = self.get_minuta()
        item['creado_el'] = {'iso':DateConvert(self.creado_el).date_string_display('%Y-%m-%d'),
                                'human':DateConvert(self.creado_el).date_string_display('%d-%m-%Y')}
        item['user'] = self.user_add.toJson()
        return item

    def get_minuta(self):
        return '{}{}'.format(MEDIA_URL, self.minuta)


    class Meta:
        verbose_name = 'Minuta'
        verbose_name_plural = 'Minutas'
        ordering = ['creado_el']

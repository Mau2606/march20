from crum import get_current_request
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.forms import model_to_dict
from core.apiTribunal.validations.validators import validate_rut, format_rut_label

from config.settings import MEDIA_URL, STATIC_URL
from core.user.choices import OptionsUnidad, OptionsCargo


class User(AbstractUser):
    image = models.ImageField(upload_to='users/%Y/%m/%d', null=True, blank=True)
    token = models.UUIDField(primary_key=False, editable=False, null=True, blank=True)
    unidad = models.IntegerField(choices=OptionsUnidad.choices, verbose_name='Unidad', null=True, blank=True)
    cargo = models.IntegerField(choices=OptionsCargo.choices, verbose_name='Cargo', null=True, blank=True)
    username = models.CharField(
        verbose_name='RUN',
        max_length=12,
        unique=True,
        help_text='Requerido. Ingrese su RUN sin puntos y con DV',
        validators=[validate_rut],
        error_messages={
            'unique': "Ya existe un usuario con ese RUN",
        },
    )
    fecha_cumple = models.DateField(verbose_name='Cumpleaños', max_length=10,
                                    help_text='Opcional. No aparecerá el año de nacimiento en la sección de cumpleaños.',
                                    null=True, blank=True)
    anexo = models.IntegerField(null=True, blank=True, verbose_name="Anexo Telefónico")

    def __str__(self):
        return self.shortName()

    def get_username(self):
        self.username = format_rut_label(self.username)
        return self.username

    def get_image(self):
        if self.image:
            return '{}{}'.format(MEDIA_URL, self.image)
        return '{}{}'.format(STATIC_URL, 'img/empty.png')

    def shortName(self):
        if self.first_name != '' and self.last_name != '':
            return f'{self.first_name[0].upper()}. {self.last_name.split()[0].capitalize()}'
        return self.username

    def estado_actual(self):
        return {'color': 'bg-success', 'estado': 'A'} if self.is_active else {'color': 'bg-danger', 'estado': 'I'}

    def toJson(self):
        item = model_to_dict(self, exclude=['password', 'user_permissions', 'last_login', 'is_superuser',
                                            'is_staff', 'is_active', 'date_joined'])
        if self.last_login:
            item['last_login'] = self.last_login.strftime('%Y-%m-%d')
        item['date_joined'] = self.date_joined.strftime('%Y-%m-%d')
        item['image'] = self.get_image()
        item['username'] = self.get_username()
        item['full_name'] = self.get_full_name()
        item['short_name'] = self.shortName()
        item['unidad'] = self.get_unidad_display()
        item['cargo'] = self.get_cargo_display()
        item['estado'] = self.estado_actual()
        item['fecha_cumple'] = '' if self.fecha_cumple == None else self.fecha_cumple.strftime('%d-%m-%Y')
        item['anexo'] = '' if self.anexo == None else self.anexo
        item['groups'] = [{'id': g.id, 'name': g.name} for g in self.groups.all()]
        return item

    def get_group_session(self):
        try:
            request = get_current_request()
            groups = self.groups.all()
            if groups.exists():
                if 'group' not in request.session:
                    request.session['group'] = groups[0]
        except:
            pass

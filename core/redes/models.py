from django.db import models
from django.forms import model_to_dict

from simple_history.models import HistoricalRecords

# Create your models here.
from core.apiTribunal.validations.validators import validate_rut
from core.user.models import User


class Region(models.Model):
    nombre = models.CharField(max_length=50, verbose_name="Región")
    lat = models.DecimalField(max_digits=7, decimal_places=4, verbose_name="Latitud")
    lng = models.DecimalField(max_digits=7, decimal_places=4, verbose_name="Logitud")

    def __str__(self):
        return self.nombre

    def toJson(self):
        item = model_to_dict(self)
        return item

    class Meta:
        verbose_name = 'Region'
        verbose_name_plural = 'Regiones'
        ordering = ['-lat']


class Provincia(models.Model):
    nombre = models.CharField(max_length=50, verbose_name="Provincia")
    lat = models.DecimalField(max_digits=7, decimal_places=4, verbose_name="Latitud")
    lng = models.DecimalField(max_digits=7, decimal_places=4, verbose_name="Logitud")
    region = models.ForeignKey(Region, null=True, blank=True, on_delete=models.SET_NULL,
                               related_name='regionID', verbose_name='Región')

    def __str__(self):
        return self.nombre

    def toJson(self):
        item = model_to_dict(self)
        return item

    class Meta:
        verbose_name = 'Provincia'
        verbose_name_plural = 'Provincias'
        ordering = ['region', 'nombre']


class Comuna(models.Model):
    nombre = models.CharField(max_length=50, verbose_name="Comuna")
    lat = models.DecimalField(max_digits=7, decimal_places=4, verbose_name="Latitud")
    lng = models.DecimalField(max_digits=7, decimal_places=4, verbose_name="Logitud")
    provincia = models.ForeignKey(Provincia, null=True, blank=True, on_delete=models.SET_NULL,
                                  related_name='provinciaID', verbose_name='Provincia')
    region = models.ForeignKey(Region, null=True, blank=True, on_delete=models.SET_NULL,
                               related_name='regionComID', verbose_name='Region')

    def __str__(self):
        return self.nombre

    def toJson(self):
        item = model_to_dict(self)
        item['lat'] = str(self.lat)
        item['lng'] = str(self.lng)
        item['region'] = self.region.toJson()
        return item

    class Meta:
        verbose_name = 'Comuna'
        verbose_name_plural = 'Comunas'
        ordering = ['provincia', 'nombre']


class Institucion(models.Model):
    nombre = models.CharField(max_length=150, verbose_name="Nombre", unique=True,
                              help_text='EJ: Corporación de Asistencia Judicial de San Miguel')
    # nombre_corto = models.CharField(max_length=150, null=True, blank=True, default='', verbose_name="Nombre Corto o Social", help_text='EJ: CAJ San Miguel' )
    rut_sitfa = models.CharField(
        max_length=12,
        blank=True,
        null=True,
        validators=[validate_rut],
        verbose_name="RUT SITFA",
        help_text='Ingrese sin puntos ni guión y con dígito verificador'
    )
    # region = models.ForeignKey(Region, on_delete=models.SET_NULL, null=True, blank=True, related_name='inst_region', verbose_name='Región')
    # provincia = models.ForeignKey(Provincia, on_delete=models.SET_NULL, null=True, blank=True, related_name='inst_provincia',verbose_name='Provincia')
    comuna = models.ForeignKey(Comuna, on_delete=models.SET_NULL, null=True, blank=True, related_name='inst_comuna',
                               verbose_name='Comuna')
    direccion = models.CharField(max_length=150, verbose_name="Dirección")
    territorio = models.ManyToManyField(Comuna, related_name='inst_territorio', verbose_name="Comunas de atención")
    emails = models.CharField(max_length=256, null=True, blank=True, verbose_name="Emails",
                              help_text='Separar con comas(,) si ingresa más de un e-mail', )
    fono = models.CharField(max_length=256, null=True, blank=True, verbose_name="Teléfonos")
    estado = models.PositiveSmallIntegerField(choices=[(1, 'Activo'), (2, 'Inactivo')], null=True, blank=True,
                                              default=1, verbose_name="Estado")
    fecha_estado = models.DateTimeField(auto_now=True, verbose_name='Fecha Ult. Actualización', null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='inst_user',
                             verbose_name="Registrado por")
    history = HistoricalRecords()

    def __str__(self):
        return self.nombre

    def toJson(self):
        item = model_to_dict(self)
        item['territorio'] = [{'id': c.id, 'nombre': c.nombre} for c in self.territorio.all()]
        item['rut_sitfa'] = self.rut_sitfa if not self.rut_sitfa == None else ''
        item['comuna'] = self.comuna.toJson()
        item['user'] = self.user.toJson()
        item['ult_actualizacion'] = self.fecha_estado.strftime(f'El día %d/%m/%Y a las %H:%M horas realizada por {self.user}')
        item['profesionales'] = [p.toJson() for p in self.pro_institucion.all()]
        return item

    class Meta:
        verbose_name = 'Institución'
        verbose_name_plural = 'Instituciones'
        ordering = ['nombre']


class Profesional(models.Model):
    run_pro = models.CharField(
        verbose_name='RUN',
        max_length=12,
        unique=True,
        help_text='Requerido. Ingrese su RUN sin puntos y con DV',
        validators=[validate_rut],
        error_messages={
            'unique': "Ya existe un profesional con ese RUN",
        },
    )
    nombres = models.CharField(max_length=150, verbose_name="Nombres")
    apellidos = models.CharField(max_length=150, verbose_name="Apellidos")

    cargo = models.IntegerField(
        choices=[('', 'Seleccione cargo'), (1, 'Abogado'), (2, 'Trabajador Social'), (3, 'Psicólogo'), (4, 'Jefe'),
                 (5, 'Director'), (6, 'Coordinador')], verbose_name='Cargo')
    email = models.EmailField(null=True, verbose_name="Email")
    fono = models.CharField(max_length=12, null=True, blank=True, verbose_name="Fono",
                            help_text='9 ó 2 + ocho número')
    institucionId = models.ForeignKey(Institucion, null=True, blank=True,
                                    on_delete=models.SET_NULL, verbose_name='Institución',
                                    related_name='pro_institucion')
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='pro_user',
                             verbose_name="Registrado por")
    history = HistoricalRecords()

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"

    def toJson(self):
        item = model_to_dict(self)
        item['nombre_completo'] = f"{self.nombres} {self.apellidos}"
        item['institucionId'] = {'id':self.institucionId.id, 'nombre':self.institucionId.nombre}
        item['cargo'] = {'id': self.cargo, 'pro': self.get_cargo_display()}
        item['user'] = self.user.toJson()
        return item

    class Meta:
        verbose_name = 'Profesional'
        verbose_name_plural = 'Profesionales'
        ordering = ['apellidos']

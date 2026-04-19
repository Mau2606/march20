import datetime
import os,django
os.environ.setdefault ("DJANGO_SETTINGS_MODULE", "config.settings") # project_name nombre del proyecto
django.setup()
from datetime import date, timedelta
from core.sala.models.lectura.models import  LecturaFallo
from core.apiTribunal.choices.choices_lecturas import OpEstadoLectura
from core.apiTribunal.converters.date import DateConvert


class Prueba():
    def lecturas(self, hoy = date.today()):
        lecturas, datos, fechas = {}, [], []
        dias = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes']

        lu = hoy + timedelta(0 - hoy.weekday())
        vi = hoy + timedelta(4 - hoy.weekday())

        for i in range(0,5):
            fechas.append( {f'{dias[i]}': DateConvert(hoy + timedelta(i - hoy.weekday())).date_string_display()} )

        data = LecturaFallo.objects.filter(lectura_programada__gte = lu, lectura_programada__lte = vi)
        for lectura in data:
            datos.append({
                 'fecha_lectura': DateConvert(lectura.lectura_programada).date_string_display(),
                 'rit': lectura.rit_lectura,
                 'hora': DateConvert(lectura.hora_programada).time_string_display(),
                 'sala': lectura.sala_programada,
                 'juez': lectura.user_juez.shortName(),
                 'estado': OpEstadoLectura(lectura.estado_lectura)
            })

        lecturas['fechas'] = fechas
        lecturas['datos'] = datos

        return lecturas



if __name__ == "__main__":
    obj = Prueba()
    d = obj.lecturas()


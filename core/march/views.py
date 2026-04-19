import datetime
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import render
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import TemplateView

from core.oficio.models import Oficio
from core.plazo.models import Plazo
from core.user.models import User
from core.user.choices import OptionsUnidad
from core.redes.models import Institucion
from core.sala.models.lectura.models import LecturaFallo

zoomID = [
    {'nombre': 'Sala 1', 'id': '990 173 7032', 'user': '1jfsanmiguel@gmail.com', 'pass': 'junio2012'},
    {'nombre': 'Sala 2', 'id': '823 047 9074', 'user': 'zoom_jf1sanmiguel06@pjud.cl', 'pass': 'A123456b'},
    {'nombre': 'Sala 3', 'id': '532 036 2816', 'user': 'zoom_jf1sanmiguel03@pjud.cl', 'pass': 'A123456b'},
    {'nombre': 'Sala 4', 'id': '596 629 2687', 'user': 'zoom_1familiasm@pjud.cl', 'pass': 'A123456b'},
    {'nombre': 'Sala 5', 'id': '596 629 2687', 'user': 'zoom_jf1sanmiguel04@pjud.cl', 'pass': 'A123456b'},
    {'nombre': 'Sala 6', 'id': '341 910 3010', 'user': 'zoom_jf1sanmiguel07@pjud.cl', 'pass': 'A123456b'},
    {'nombre': 'Sala 7', 'id': '884 004 6585', 'user': 'zoom_jf1sanmiguel08@pjud.cl', 'pass': 'A123456b'},
    {'nombre': 'Sala 8', 'id': '294 855 4064', 'user': 'zoom_jf1sanmiguel_pub01@pjud.cl', 'pass': 'A123456b'},
    {'nombre': 'MINISTRO DE FE', 'id': '839 053 9290'},
    {'nombre': 'SALA REUNIONES', 'id': '588 563 0919'},
]


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard.html'

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        self.usuario = request.user
        return super().dispatch(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        request.user.get_group_session()
        return super().get(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = []
        try:
            fechaObj = datetime.datetime.strptime(request.POST['fecha'], '%Y-%m-%d')
            data = LecturaFallo().lecturaSemanal(fechaObj)
        except Exception as e:
            data['error'] = str(e)

        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['bienvenido'] = 'Bienvenid@'
        context['title'] = 'Panel de Gestión'
        context['entity'] = 'dashboard'
        context['plazos'] = self._plazo_dashboard()
        context['lecturas'] = LecturaFallo().lecturaSemanal()
        _year = datetime.datetime.today().year
        context['anio'] = _year
        context['oficios'] = Oficio.objects.filter(tribunal=1, fecha_ingreso__year=_year).count()
        context['instituciones'] = Institucion.objects.all().count()
        context['plazos_general'] = {'revisados': Plazo.objects.filter(estado=2).count(),
                                     'pendientes': Plazo.objects.filter(estado=1).count(),
                                     'no_vencidos': Plazo.objects.filter(estado=1, fecha_add__year=_year,
                                                                         fecha_revisada__gte=datetime.datetime.today()).count(),
                                     'vencidos': Plazo.objects.filter(estado=1, fecha_add__year=_year,
                                                                      fecha_revisada__isnull=True).count(),
                                     }
        context['nro_lecturas'] = {
            'pendientes': LecturaFallo.objects.filter(estado_lectura=1, fecha_updated__year=_year).count(),
            'realizadas': LecturaFallo.objects.filter(estado_lectura=2, fecha_updated__year=_year).count(),
            'no_vencidos': LecturaFallo.objects.filter(estado_lectura=1, fecha_created__year=_year,
                                                       lectura_programada__gte=datetime.datetime.today()).count(),
            'vencidos': LecturaFallo.objects.filter(estado_lectura=1, fecha_created__year=_year,
                                                    lectura_programada__lt=datetime.datetime.today()).count()}

        context['zoom_ids'] = self._zoom_ids(self.usuario.unidad)
        context['cumple'] = self._birthDay()
        return context

    def _plazo_dashboard(self):
        data = {}
        fecha = datetime.date.today()
        mis_plazos = Plazo.objects.filter(ingresado_por=self.usuario.id)
        data['total'] = mis_plazos.count()
        data['pendientes'] = mis_plazos.filter(estado=1).count()
        data['revisados'] = mis_plazos.filter(estado=2).count()
        data['vencidos'] = mis_plazos.filter(estado=1, fecha_revision__lt=fecha).count()
        data['no_vencidos'] = mis_plazos.filter(estado=1, fecha_revision__gte=fecha).count()
        return data

    def _zoom_ids(self, unidad):

        for sala in zoomID:
            if unidad != 2:
                sala['user'] = ''
                sala['pass'] = ''

        return zoomID

    def _birthDay(self):
        data = []
        unidades = [
            'Causa', 'Sala', 'Atención de Público', 'Servicio',
            'Cumplimiento', 'Administrador', 'Consejo Técnico', 'Jueces']
        for u in (
                User.objects.filter(is_active=True, fecha_cumple__isnull=False).values_list('first_name', 'last_name',
                                                                                            'unidad',
                                                                                            'fecha_cumple')):
            dia = u[3].day
            mes = u[3].month
            _mes = datetime.datetime.today().month
            _dia = datetime.datetime.today().day
            color = ['bg-success', 'border-dark'] if dia == _dia and mes == _mes else ['', 'border-success']
            data.append(
                {'nombre': f"{u[0].split(' ')[0]} {u[1]}", 'unidad': unidades[u[2] - 1], 'dia': dia, 'mes': mes,
                 'color': color})
        ordena_listado = sorted(data, key=lambda x: (x['mes'], x['dia'], x['nombre']))
        return self._cumples_por_mes(ordena_listado)

    def _cumples_por_mes(self, data):
        meses = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio',
                 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
        cumples = {}

        for m in meses:
            cumple_mes = []
            # print(m)
            for cum in data:
                if meses.index(m) + 1 == cum['mes']:
                    cumple_mes.append(cum)
            cumples[f'{m}'] = cumple_mes
        return cumples


def page_not_found404(request, exception):
    return render(request, '404.html')

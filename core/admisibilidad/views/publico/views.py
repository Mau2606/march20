from django.db.models import Q
from django.utils import timezone
from datetime import datetime

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from core.admisibilidad.forms.publico.forms import AdmisibilidadForm, AdmisibilidadFiltroForm
from core.admisibilidad.models import Admisibilidad
from core.login.mixin import ValidatePermissionRequiredMixin


# Create your views here.


class AdmisibilidadAddListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    Model = Admisibilidad
    template_name = 'publico/add.html'
    success_url = reverse_lazy('admisibilidad:adm_list')
    form_class = AdmisibilidadForm
    permission_required = 'add_admisibilidad', 'view_admisibilidad', 'change_admisibilidad'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'list':
                materia = request.POST['materia']
                # materias = Q(rit__startswith=materia) | Q(rit__startswith='I') if materia == 'P' else Q(
                #    rit__startswith=materia)
                materias = Q(rit__startswith=materia)
                fecha = datetime.strptime(request.POST['fecha'], "%d/%m/%Y")
                fecha_inicio = datetime.combine(fecha, datetime.min.time())
                fecha_fin = datetime.combine(fecha, datetime.max.time())
                data = []
                for i in Admisibilidad.objects.filter(Q(estado_adm=1), materias,
                                                      date_add__range=(fecha_inicio, fecha_fin)):
                    data.append(i.toJson())
            elif action == 'add':
                form = self.get_form()
                data = form.save(request.user)
            elif action == 'derivacion':

                if len(request.POST.getlist('chk_derivacion[]')) == 0:
                    data['error'] = 'Debe seleccionar al menos una opción'
                else:
                    for id in request.POST.getlist('chk_derivacion[]'):
                        adm = Admisibilidad.objects.get(pk=id)
                        adm.estado_user = request.user
                        adm.estado_adm = 2 if adm.rit[0] == 'P' or adm.rit[0] == 'I' else 3
                        adm.save()
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Ingreso Admisibilidad'
        context['icon'] = 'fas fa-filter'
        context['color_title'] = 'text-info'
        context['modal_color'] = 'primary'
        context['actionList'] = 'list'
        context['actionForm'] = 'add'
        context['formfilter'] = AdmisibilidadFiltroForm
        context['list_url'] = self.success_url
        context['entity'] = 'Admisibilidad'
        return context


class AdmisibilidadHistoryListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    Model = Admisibilidad
    template_name = 'publico/history.html'
    success_url = reverse_lazy('admisibilidad:adm_history')
    form_class = AdmisibilidadForm
    permission_required = 'view_admisibilidad'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'list':
                data = []
                materia = request.POST['materia']
                year = request.POST['year']
                materias = Q(rit__startswith=materia) | Q(rit__startswith='I') if materia == 'P' else Q(
                    rit__startswith=materia)

                if materia == '':
                    for i in Admisibilidad.objects.filter(materias, rit__endswith=year).order_by('date_add'):
                        id_list = {'id_list': int(i.rit.split('-')[1])}
                        id_list |= i.toJson()
                        data.append(id_list)
                else:
                    data = self.list_create(year, materia)
            elif action == 'history':
                id = request.POST['id']
                data = Admisibilidad.historialJson(Admisibilidad, id)
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Historial Admisibilidad'
        context['icon'] = 'fas fa-filter'
        context['color_title'] = 'text-success'
        context['modal_color'] = 'info'
        context['actionList'] = 'list'
        context['actionForm'] = ''
        context['formfilter'] = AdmisibilidadFiltroForm
        context['list_url'] = self.success_url
        context['entity'] = 'Admisibilidad'
        return context

    def list_create(self, year_matter, matter):

        listado = Admisibilidad.objects.filter(rit__endswith=year_matter, rit__startswith=matter)

        def listado_obtenido(listado):
            datos = []
            for i in listado:
                id_list = {'id_list': int(i.rit.split('-')[1])}
                id_list |= i.toJson()
                datos.append(id_list)
            return datos

        def obtener_mayor(listado):
            record_last = 0
            for i in listado:
                aux = int(i.rit.split('-')[1])
                record_last = aux if aux > record_last else record_last

            return record_last

        def crear_listado_incial(mayor):
            datos = {}
            for i in range(1, mayor + 1):
                datos[i] = {
                    'id_list': i,
                    'id': i,
                    'rit': f'{matter}-{i}-{year_matter}',
                    'forma_ingreso': {'nombre': 'S/I'},
                    'evaluacion_puig': '',
                    'notas_publico': 'Sin observaciones',
                    'juez': '',
                    'indicaciones_juez': '',
                    'ct': '',
                    'sugerencias': '',
                    'proveedor': '',
                    'prioridad': '',
                    'proveido': '',
                    'estado_adm': {'nombre': 'S/I'},
                    'estado_user': {'short_name': 'S/I'},
                    'date_add': 'S/I',
                    'date_upd': 'S/I'
                }
            return datos

        if listado.count() == 0:
            return []
        else:
            listado_total = crear_listado_incial(obtener_mayor(listado))

        for reg in listado_obtenido(listado):
            for k, v in listado_total.items():
                if reg['id_list'] == v['id_list']:
                    listado_total[k] = reg
                    break

        return list(listado_total.values())

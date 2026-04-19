from django.db.models import Q
from django.utils import timezone
from datetime import datetime

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from core.admisibilidad.forms import AdmisibilidadForm, AdmisibilidadFiltroForm
from core.admisibilidad.models import Admisibilidad
from core.login.mixin import ValidatePermissionRequiredMixin


# Create your views here.


class AdmisibilidadAddListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    Model = Admisibilidad
    template_name = 'admisibilidad/add.html'
    success_url = reverse_lazy('admisibilidad:adm_list')
    form_class = AdmisibilidadForm
    permission_required = 'add_admisibilidad', 'view_admisibilidad', 'change_admisibilidad'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'list':
                materia = request.POST['materia']
                materias = Q(rit__startswith=materia) | Q(rit__startswith='I') if materia == 'P' else Q(
                    rit__startswith=materia)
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
                    data['error'] = 'Debe seleccionar al menos un plazo para revisión'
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


class AdmisibilidadJuezListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    Model = Admisibilidad
    template_name = 'admisibilidad/juez.html'
    success_url = reverse_lazy('admisibilidad:juez')
    form_class = AdmisibilidadForm
    permission_required = 'add_admisibilidad', 'view_admisibilidad', 'change_admisibilidad'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'list_juez':
                # fecha = datetime.strptime(request.POST['fecha'], "%d/%m/%Y")
                # fecha_inicio = datetime.combine(fecha, datetime.min.time())
                # fecha_fin = datetime.combine(fecha, datetime.max.time())
                #materia = request.POST['materia']
                materias = Q(rit__startswith='P') | Q(rit__startswith='I')

                data = []
                for i in Admisibilidad.objects.filter(Q(estado_adm=2), materias):
                    data.append(i.toJson())
            elif action == 'derivacion':

                if len(request.POST.getlist('chk_derivacion[]')) == 0:
                    data['error'] = 'Debe seleccionar al menos un plazo para revisión'
                else:
                    for id in request.POST.getlist('chk_derivacion[]'):
                        adm = Admisibilidad.objects.get(pk=id)
                        adm.estado_user = request.user
                        adm.estado_adm = 5
                        adm.save()
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Admisibilidad - Bandeja Juez'
        context['icon'] = 'fas fa-filter'
        context['color_title'] = 'text-primary'
        context['modal_color'] = 'primary'
        context['actionList'] = 'list'
        context['actionForm'] = 'derivacion'
        context['formfilter'] = AdmisibilidadFiltroForm
        context['list_url'] = self.success_url
        context['entity'] = 'Admisibilidad'
        return context
class AdmisibilidadHistoryListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    Model = Admisibilidad
    template_name = 'admisibilidad/history.html'
    success_url = reverse_lazy('admisibilidad:adm_history')
    form_class = AdmisibilidadForm
    permission_required = 'add_admisibilidad', 'view_admisibilidad', 'change_admisibilidad'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            print(action)
            if action == 'list':
                data = []
                materia = request.POST['materia']
                materias = Q(rit__startswith=materia) | Q(rit__startswith='I') if materia == 'P' else Q(
                    rit__startswith=materia)
                for i in Admisibilidad.objects.filter(materias):
                    data.append(i.toJson())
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

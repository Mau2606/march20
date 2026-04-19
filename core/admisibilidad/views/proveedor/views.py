from django.db.models import Q
from django.utils import timezone
from datetime import datetime

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView

from core.admisibilidad.forms.proveedor.forms import AdmisibilidadProFiltroForm
from core.admisibilidad.models import Admisibilidad
from core.login.mixin import ValidatePermissionRequiredMixin


# Create your views here.


class AdmisibilidadProveedorListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    Model = Admisibilidad
    queryset = Admisibilidad.objects.all()
    template_name = 'proveedor/list.html'
    success_url = reverse_lazy('admisibilidad:adm_proveedor')
    permission_required = 'add_admisibilidad', 'view_admisibilidad', 'change_admisibilidad'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']

            if action == 'list':
                est_proveido = request.POST['filtroEstado']
                proveedor = request.POST['filtroProveedor']
                criterios = Q(estado_adm=6, proveido=est_proveido) if proveedor == '0' else Q(estado_adm=6, proveido=est_proveido, proveedor=proveedor)
                data = []
                for i in Admisibilidad.objects.filter(criterios):
                    data.append(i.toJson())
            elif action == 'upd':
                adm = Admisibilidad.objects.get(pk=request.POST['id'])
                adm.proveido = True
                adm.estado_user = request.user
                adm.save()
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    # def get(self, request, *arg, **kwargs):
    #     print(request.GET)
    #     #action = request.GET['action']
    #     data = []
    #     # if action == 'list':
    #     #     est_proveido = request.GET['filtroEstado']
    #     #     print(est_proveido)
    #     #
    #     #     for i in Admisibilidad.objects.filter(Q(estado_adm=6, proveido=est_proveido)):
    #     #         data.append(i.toJson())
    #
    #     return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Admisibilidad - Bandeja Proveedor'
        context['usuario'] = {'jefe': 1, 'issu': 0}
        context['icon'] = 'fas fa-filter'
        context['color_title'] = 'text-info'
        context['modal_color'] = 'primary'
        context['actionList'] = 'list'
        context['actionForm'] = 'add'
        context['formfilter'] = AdmisibilidadProFiltroForm
        context['list_url'] = self.success_url
        context['entity'] = 'Admisibilidad'
        return context

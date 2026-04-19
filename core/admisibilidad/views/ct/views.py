from django.db.models import Q
from django.utils import timezone
from datetime import datetime

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView, CreateView, UpdateView

from core.admisibilidad.forms.ct.forms import AdmisibilidadCTForm
from core.admisibilidad.models import Admisibilidad
from core.login.mixin import ValidatePermissionRequiredMixin


# Create your views here.


class AdmisibilidadCTListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    Model = Admisibilidad
    template_name = 'ct/list.html'
    queryset = Admisibilidad.objects.all()
    # form_class = AdmisibilidadJuezForm
    #success_url = reverse_lazy('admisibilidad:adm_juez')
    permission_required = 'add_admisibilidad', 'view_admisibilidad', 'change_admisibilidad'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'list':
                materias = Q(rit__startswith='F') 
                data = []
                for i in Admisibilidad.objects.filter(Q(estado_adm=3), materias):
                    data.append(i.toJson())
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Admisibilidad - Bandeja C. T.'
        context['modalTitle'] = 'Indicaciones para Proveído'
        context['color'] = 'success'
        context['color_title'] = 'text-danger'
        context['icon'] = 'fas fa-filter'
        context['actionList'] = 'list'
        context['actionForm'] = 'derivacion'
        #context['list_url'] = self.success_url
        context['form'] = AdmisibilidadCTForm
        context['entity'] = 'Admisibilidad'
        return context


class AdmisibilidadCTUpdateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, UpdateView):
    Model = Admisibilidad
    form_class = AdmisibilidadCTForm
    queryset = Admisibilidad.objects.all()
    permission_required = 'view_admisibilidad', 'change_admisibilidad'

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        self.object = self.get_object()
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        action = request.POST['action']
        try:
            if action == 'derivacion':
                form = self.get_form()
                data = form.save(request.user)
            else:
                data['error'] = ' No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

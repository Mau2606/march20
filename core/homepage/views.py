import json

from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import TemplateView, View, ListView
from datetime import date
from .models import IngresoMinimo, CompetenciaFamilia
from core.redes.models import Institucion,Profesional
from core.apiTribunal.util.utm import Utms
from core.apiTribunal.util.immr import IMRM
from .forms import  UTMCalculatorForm, IMRMForm, ComunaForm, InstitucionForm


class IndexView(ListView):
    model = CompetenciaFamilia
    template_name = 'index.html'

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        context = {}

        context['tribunal_dict'] = [d.toJson() for d in CompetenciaFamilia.objects.all()]
        context['institucion_dict'] = [i.toJson() for i in Institucion.objects.all()]
        context['profesional_dict'] = [p.toJson() for p in Profesional.objects.all()]

        return JsonResponse(context, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['action'] = 'searchdata'
        context['utm_dict'] = Utms().UTM_dict()
        context['imrm_dict'] = IngresoMinimo().selIngreso()
        context['utm_cal'] = UTMCalculatorForm()
        context['imrm_table'] = [n for n in range(0, 10)]
        context['form_imrm'] = IMRMForm()
        context['form_tribunal'] = ComunaForm()
        context['form_institucion'] = InstitucionForm

        return context

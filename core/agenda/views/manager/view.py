from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import TemplateView
from django.utils.decorators import method_decorator


from core.apiTribunal.converters.date import Bloques
from core.apiTribunal.util.feriados import Feriados

from core.login.mixin import ValidatePermissionRequiredMixin

class ManagerView(LoginRequiredMixin, ValidatePermissionRequiredMixin, TemplateView):
    template_name = 'manager/index.html'

    def post(self, request, *args, **kwargs):
        pass

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['icon'] = 'fas fa-door-open'
        context['title'] = 'Apertura de Salas'
        # context['list_url'] = self.success_url
        context['entity'] = 'Solicitud'
        context[''] = 'buscarHoras'
        context['block_nro'] = Bloques().formateoDeBloques()
        context['feriados'] = Feriados().obtener_fechas()['fechas']
        return context

from django.http import JsonResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import FormView
from django.utils.decorators import method_decorator

from core.agenda.forms.solicitud.forms import SolicitudHoraForm
#from core.agenda.models import Criterio
from core.login.mixin import ValidatePermissionRequiredMixin


class SolicitudHoraView(LoginRequiredMixin, ValidatePermissionRequiredMixin, FormView):
    #model = Criterio
    form_class = SolicitudHoraForm
    template_name = 'solicitud/horas.html'
    #success_url = reverse_lazy('agenda:criterio_list')
    # permission_required = 'user.add_user'
    #url_redirect = success_url

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']

            if action == 'buscarHoras':
                data = []
                # for i in Criterio.objects.all():
                #     data.append(i.toJson())
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['icon'] = 'fas fa-clock'
        context['title'] = 'Solicitud de Hora'
        #context['list_url'] = self.success_url
        context['entity'] = 'Solicitud'
        return context
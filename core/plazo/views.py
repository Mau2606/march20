import datetime

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.urls import reverse_lazy
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView, CreateView, UpdateView
from django.utils.decorators import method_decorator

from core.plazo.forms import PlazoForm, PlazoFiltroForm
from core.plazo.models import Plazo

from core.login.mixin import ValidatePermissionRequiredMixin

from core.apiTribunal.util.feriados import Feriados
from .tasks import email_plazos


# Lista de todos los plazo
class PlazoListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    # modelo
    model = Plazo
    # plantilla
    template_name = 'plazo/list.html'
    permission_required = 'view_Plazo'

    def post(self, request, *args, **kwargs):
        data = {}
        try:

            action = request.POST['action']
            estado = request.POST['filtroEstado']

            if action == 'searchdata':
                data = []
                for i in Plazo.objects.filter(estado=estado):
                    data.append(i.toJson())
            elif action == 'review_plazos':
                data = []
                if len(request.POST.getlist('chk_revision[]')) <= 0:
                    data['error'] = 'Debe seleccionar al menos un plazo para revisión'
                else:
                    for id in request.POST.getlist('chk_revision[]'):
                        plazo = Plazo.objects.get(pk=id)
                        plazo.revisado_por_id = request.user.id
                        plazo.estado = 2
                        plazo.fecha_revisada = datetime.date.today()
                        plazo.save()
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Listado de plazos'
        context['color_title'] = 'text-success'
        context['icon'] = 'fas fa-list-alt'
        context['create_url'] = reverse_lazy('plazo:plazo_add')
        context['list_url'] = reverse_lazy('plazo:plazo_list')
        context['entity'] = 'Plazos'
        context['formEstado'] = PlazoFiltroForm()
        context['action'] = 'review_plazos'
        # fun.delay()
        x = email_plazos.delay()
        print(" resultado =>>", x)
        return context


# Lista de plazos del usuario
class MisPlazosListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    # modelo
    model = Plazo
    # plantilla
    template_name = 'plazo/mylist.html'
    success_url = reverse_lazy('plazo:plazo_mylist')
    permission_required = 'view_Plazo', 'change_Plazo'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            estado = request.POST['filtroEstado']
            if action == 'searchdata':
                data = []
                for i in Plazo.objects.filter(estado=estado, ingresado_por_id=request.user.id):
                    data.append(i.toJson())
            elif action == 'review_plazos':
                if len(request.POST.getlist('chk_revision[]')) <= 0:
                    data['error'] = 'Debe seleccionar al menos un plazo para revisión'
                else:
                    data = []
                    for id in request.POST.getlist('chk_revision[]'):
                        plazo = Plazo.objects.get(pk=id)
                        plazo.revisado_por_id = request.user.id
                        plazo.estado = 2
                        plazo.fecha_revisada = datetime.date.today()
                        plazo.save()
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Mis plazos'
        context['icon'] = 'fas fa-hand-rock'
        context['color_title'] = 'text-info'
        context['list_url'] = self.success_url
        context['create_url'] = reverse_lazy('plazo:plazo_add')
        context['entity'] = 'Plazos'
        context['formEstado'] = PlazoFiltroForm()
        context['formPlazo'] = PlazoForm()
        context['feriados'] = Feriados().obtener_fechas()['fechas']
        context['action'] = 'review_plazos'
        return context


class PlazoCreateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    model = Plazo
    form_class = PlazoForm
    # template_name = 'plazo/create.html'
    # success_url = reverse_lazy('plazo:plazo_mylist')
    permission_required = 'add_Plazo'
    # url_redirect = success_url

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            form = self.get_form()
            data = form.save(request.user)
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     context['title'] = 'Ingreso de Plazo'
    #     context['icon'] = 'fas fa-plus-circle'
    #     context['color_title'] = 'text-primary text-bold'
    #     context['list_url'] = self.success_url
    #     context['entity'] = 'Plazos'
    #     context['action'] = 'add_plazo'
    #     context['feriados'] = ['2021-11-18', '2021-12-08', '2021-12-25']
    #     return context


class PlazoUpdateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, UpdateView):
    model = Plazo
    form_class = PlazoForm
    # template_name = 'plazo/create.html'
    # success_url = reverse_lazy('plazo:plazo_mylist')
    permission_required = 'add_Plazo'

    # url_redirect = success_url

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        self.object = self.get_object()
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            form = self.get_form()
            data = form.save(request.user)
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     context['title'] = 'Ingreso de Plazo'
    #     context['icon'] = 'fas fa-plus-circle'
    #     context['color_title'] = 'text-primary text-bold'
    #     context['list_url'] = self.success_url
    #     context['entity'] = 'Plazos'
    #     context['action'] = 'add_plazo'
    #     context['feriados'] = ['2021-11-18', '2021-12-08', '2021-12-25']
    #     return context



    
    
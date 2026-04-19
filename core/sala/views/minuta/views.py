from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView, CreateView

from config import settings
from core.sala.forms.minuta.forms import MinutaForm, MinutaFiltroEstado
from core.sala.models.minuta.models import Minuta
from core.login.mixin import ValidatePermissionRequiredMixin
import os


class MinutaListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    # modelo
    model = Minuta
    # plantilla
    template_name = 'minuta/list.html'

    permission_required = 'view_Minuta'

    # @method_decorator(login_required)
    # @method_decorator(csrf_exempt)
    # def dispatch(self, request, *args, **kwargs):
    #     return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            estado = request.POST['estado']

            if action == 'searchdata':
                data = []
                for i in Minuta.objects.filter(estado=estado):
                    data.append(i.toJson())
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Listado de Minutas de pruebas'
        context['color_title'] = 'text-warning'
        context['icon'] = 'far fa-copy'
        context['create_url'] = reverse_lazy('sala:minuta_add')
        context['list_url'] = reverse_lazy('sala:minuta_list')
        context['entity'] = 'Sala'
        context['formEstado'] = MinutaFiltroEstado()
        return context

class MinutaCreateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    model = Minuta
    form_class = MinutaForm
    template_name = 'minuta/create.html'
    success_url = reverse_lazy('sala:minuta_list')
    permission_required = 'add_Minuta'
    url_redirect = success_url

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'add':
                form = self.get_form()
                data = form.save(request.user)
            else:
                data['error'] = ' No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Subir una minuta de pruebas'
        context['color_title'] = 'text-primary text-bold'
        context['icon'] = 'fas fa-file-upload'
        context['list_url'] = self.success_url
        context['entity'] = 'Sala'
        context['action'] = 'add'
        context['icon'] = 'fas fa-file-upload'
        return context


class MinutaArchivarView(LoginRequiredMixin, ValidatePermissionRequiredMixin, View):

    permission_required = 'change_Minuta'
    def get(self, request, *args, **kwargs):
        data = {}
        try:
            minuta = Minuta.objects.get(pk=self.kwargs['pk'])
            minuta.estado=2
            minuta.save()
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)


class MinutaEliminarView(LoginRequiredMixin, ValidatePermissionRequiredMixin, View):

    permission_required = 'delete_Minuta'
    def get(self, request, *args, **kwargs):
        data = {}
        try:
            mi = Minuta.objects.get(pk=self.kwargs['pk'])
            m = str(mi.minuta).split("/")
            # preparando ruta
            rutaok = "\\"+str(m[0])+"\\"+str(m[1])+"\\"+str(m[2])+"\\"+str(m[3])
            # eliminando con la ruta correcta
            os.remove(os.path.join(settings.MEDIA_ROOT + rutaok))
            # eliminado de la base de datos
            mi.delete()

        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)
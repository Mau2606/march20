from datetime import timedelta

from django.http import JsonResponse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.utils.decorators import method_decorator

from core.agenda.models import Criterio, Bloque
from core.apiTribunal.converters.date import Bloques, DateConvert
from core.login.mixin import ValidatePermissionRequiredMixin
from core.agenda.forms.criterio.forms import CriterioForm, BlockForm


class CriterioListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    model = Criterio
    template_name = 'criterio/list_criterio.html'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']

            if action == 'searchdata':
                data = []
                for i in Criterio.objects.all():
                    data.append(i.toJson())
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            print(e)
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Criterios de Sala'
        context['create_url'] = reverse_lazy('agenda:criterio_add')
        context['list_url'] = reverse_lazy('agenda:criterio_list')
        context['entity'] = 'Criterios'
        context['icon'] = 'fa fa-book'
        context['form_criterio'] = CriterioForm()
        return context

class CriterioCreateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    model = Criterio
    form_class = CriterioForm
    template_name = 'criterio/add_criterio.html'
    success_url = reverse_lazy('agenda:criterio_list')
    # permission_required = 'user.add_user'
    url_redirect = success_url

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']

            if action == 'add':
                if not Criterio.objects.filter(nombre=request.POST['nombre'], tipo=request.POST['tipo']).exists():
                    form = self.get_form()
                    data = form.save(request.user)
                else:
                    data['error'] = ' Criterio ya ingresado'
            else:
                data['error'] = ' No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Agregar de Criterio'
        context['list_url'] = self.success_url
        context['entity'] = 'Criterios'
        context['icon'] = 'fas fa-pencil-ruler'
        context['action'] = 'add'
        context['color_title'] = 'text-primary text-bold'

        return context

class CriterioDeleteView(LoginRequiredMixin, ValidatePermissionRequiredMixin, DeleteView):
    model = Criterio
    #form_class = CriterioForm
    #template_name = 'criterio/add_criterio.html'
    #success_url = reverse_lazy('agenda:criterio_list')
    # permission_required = 'delete_user'
    #url_redirect = success_url

    def dispatch(self, request, *args, **kwargs):
        self.object = self.get_object()
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}

        try:
            self.object.delete()
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)

class BlockListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    model = Bloque
    form_class = BlockForm
    template_name = 'criterio/list_criterio_block.html'
    success_url = reverse_lazy('agenda:criterio_list')
    #     # permission_required = 'user.add_user'
    url_redirect = success_url

    # @method_decorator(csrf_exempt)
    # def dispatch(self, request, *args, **kwargs):
    #     self.object = self.get_object()
    #     return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']

            if action == 'searchdata':
                data = []
                for i in Bloque.objects.filter(criterio=request.POST['id']):
                     data.append(i.toJson())
            elif action == 'saveblock':
                b = Bloques()
                horas = list(Bloque.objects.filter(criterio=request.POST['criterio']).values('hora_inicio','nro_bloques'))
                b.bloque_estado(horas,request.POST['hora_inicio'],request.POST['nro_bloques'])
                f = b.bloque_estado(horas, request.POST['hora_inicio'], request.POST['nro_bloques']) if len(horas)>0  else True
                if f:
                    form = self.get_form()
                    data = form.save()
                else:
                    data['error'] = 'Bloque o bloques ocupados'
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Listado de bloques'
        #context['list_url'] = self.success_url
        context['entity'] = 'Bloques'
        context['criterio'] = [i.toJson() for i in Criterio.objects.filter(pk=self.kwargs['pk'])][0]
        context['icon'] = 'fas fa-cubes'
        context['color_title'] = 'text-success'
        context['horas'] = Bloques().blockSelectFormat()
        context['criterio_url'] = reverse_lazy('agenda:criterio_list')
        return context

class BlockDeleteView(LoginRequiredMixin, ValidatePermissionRequiredMixin, DeleteView):
    model = Bloque
    #form_class = CriterioForm
    #template_name = 'criterio/add_criterio.html'
    #success_url = reverse_lazy('agenda:criterio_list')
    # permission_required = 'delete_user'
    #url_redirect = success_url

    def dispatch(self, request, *args, **kwargs):
        self.object = self.get_object()
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            self.object.delete()
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)
import datetime

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import render

# Create your views here.


# Lista de todos los plazo
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView, CreateView, DeleteView, UpdateView

from core.login.mixin import ValidatePermissionRequiredMixin
from core.oficio.forms import OficioFiltroForm, OficioForm, OficioJuezForm
from core.oficio.models import Oficio, OficioJuez
from core.redes.models import Institucion


class OficioListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    # modelo
    model = Oficio
    # plantilla
    template_name = 'oficio/list.html'
    permission_required = 'view_Oficio'


    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']

            if action == 'searchdata':
                data = []
                for i in Oficio.objects.filter(tribunal=request.POST['tribunal'], numero__endswith=request.POST['year'] ):
                    data.append(i.toJson())
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Libro de Oficios'
        context['color_title'] = 'text-success'
        context['icon'] = 'fas fa-book-open'
        context['create_url'] = reverse_lazy('oficio:add')
        context['list_url'] = reverse_lazy('oficio:list')
        context['entity'] = 'Oficio'
        context['formfilter'] = OficioFiltroForm()
        return context

class OficioCreateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    model = Oficio
    form_class = OficioForm
    template_name = 'oficio/create.html'

    permission_required = 'add_Oficio'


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
            elif action == 'autocomplete':
                data = []
                for i in Institucion.objects.filter(nombre__icontains=request.POST['term'])[0:15]:
                    item = i.toJson()
                    item['value'] = i.nombre
                    data.append(item)
            else:
                data['error'] = ' No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Obtener Números de Oficios'
        context['icon'] = 'fab fa-wpforms'
        context['color_title'] = 'text-info'
        #context['list_url'] = self.success_url
        context['entity'] = 'Oficio'
        context['action'] = 'add'
        context['list_url'] = reverse_lazy('oficio:list')
        #context['display'] = 'block'  if datetime.datetime.now().year > 2022 else 'none'
        context['display'] = 'block'  if self.request.user.unidad == 5 or self.request.user.is_staff == True else 'none'
        # if request.user.unidad == 5 or request.user.is_staff == True %} block{% else %} none{% endif %}

        return context

class OficioDeleteView(LoginRequiredMixin, ValidatePermissionRequiredMixin, DeleteView):
    model = Oficio
    permission_required = 'delete_Oficio'
    def post(self, request, *args, **kwargs):
        data = {}
        try:
            id = request.POST['id']
            o = Oficio.objects.get(pk=id)

            o.estado = 2
            o.save()
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

class OficioJuezListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    model = OficioJuez
    template_name = 'oficio/list_juez2.html'


    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']

            if action == 'searchdata':
                data = []
                for i in OficioJuez.objects.all().order_by('nombres','activo'):
                    data.append(i.toJson())
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)



    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Listado de Jueces- 2JF San Miguel'
        context['color_title'] = 'text-success'
        context['icon'] = 'fas fa-book-open'
        # context['create_url'] = reverse_lazy('oficio:add')
        # context['list_url'] = reverse_lazy('oficio:list')
        context['entity'] = 'Jueces del 2do.'
        context['form_juez'] = OficioJuezForm
        context['action_juez'] = 'add'
        return context

class OficioJuezCreateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    model = OficioJuez
    form_class = OficioJuezForm

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']

            if action == 'add':
                form = self.get_form()
                data = form.save(request.user)
            elif action == 'edit':
                print(request.POST)
                form = self.get_form()
                form.pk = request.POST['id']
                data = form.save(request.user)
            else:
                data['error'] = ' No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

class OficioJuezUpdateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, UpdateView):
    model = OficioJuez
    form_class = OficioJuezForm

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        self.object = self.get_object()
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'edit':
                form = self.get_form()
                data = form.save(request.user)
            else:
                data['error'] = ' No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

class OficioJuezDeleteeView(LoginRequiredMixin, ValidatePermissionRequiredMixin, DeleteView):
    model = OficioJuez
    form_class = OficioJuezForm

    @method_decorator(csrf_exempt)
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


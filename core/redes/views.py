from functools import reduce

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.db.models.sql import AND
from django.http import JsonResponse
from django.shortcuts import render

# Lista de todos los plazo
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.core.paginator import Paginator

from django_datatables_view.base_datatable_view import BaseDatatableView
from core.apiTribunal.validations.validators import _format_rut_bd
from core.login.mixin import ValidatePermissionRequiredMixin
from core.redes.forms import InstitucionForm, ProfesionalForm
from core.redes.models import Institucion, Provincia, Comuna, Profesional
from django.core.paginator import Paginator
from django.http import JsonResponse


class MiTablaDatatable(BaseDatatableView):
    model = Institucion
    template_name = 'institucion/list.html'
    columns = ['id', 'nombre', 'rut_sitfa', 'comuna', 'direccion', 'territorio', 'emails', 'fono', 'estado',
               'fecha_estado', 'user']

    # def get_initial_queryset(self):
    #     return Institucion.objects.all()
    #
    # def filter_queryset(self, qs):
    #     search = self.request.GET.get('search[value]', None)
    #     if search:
    #         qs = qs.filter(campo1__icontains=search) | qs.filter(campo2__icontains=search) | qs.filter(
    #             campo3__icontains=search)
    #     return qs
    #
    # def get_page_length(self):
    #     return self.request.GET.get('length', 25)
    #
    # def get_page_start(self):
    #     return self.request.GET.get('start', 0)
    #
    # def get_order_columns(self):
    #     order_columns = []
    #     for i in range(int(self.request.GET.get('order[0][column]', 0))):
    #         order_column = self.request.GET.get(f'order[{i}][column]', None)
    #         if order_column:
    #             order_columns.append(self.columns[int(order_column)])
    #     return order_columns
    #
    # def get_order_directions(self):
    #     order_directions = []
    #     for i in range(int(self.request.GET.get('order[0][column]', 0))):
    #         order_direction = self.request.GET.get(f'order[{i}][dir]', None)


class InstitucionListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    # modelo
    model = Institucion
    # plantilla
    template_name = 'institucion/list.html'
    permission_required = 'view_Institucion'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']

            if action == 'searchdata':
                data = []
                for i in Institucion.objects.filter(estado=1):
                    data.append(i.toJson())
            elif action == 'data_pro':
                data = []
                for i in Profesional.objects.filter(institucion_id=request.POST['id_pro']):
                    data.append(i.toJson())
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Listado de Instituciones'
        context['icon'] = 'fas fa-gopuram'
        context['color_title'] = 'text-success'
        context['create_url'] = reverse_lazy('redes:inst_add')
        context['list_url'] = reverse_lazy('redes:inst_list')
        context['entity'] = 'Instituciones'
        return context


class InstitucionCreateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    model = Institucion
    form_class = InstitucionForm
    template_name = 'institucion/create.html'
    success_url = reverse_lazy('redes:inst_list')
    permission_required = 'add_Institucion'
    url_redirect = success_url

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'inst_add':
                print(request.POST)
                form = self.get_form()
                data = form.save(request.user)
            elif action == 'filter_comuna_x_region':
                data = [{'id': '', 'text': 'Seleccione Región'}]
                if request.POST['id_reg'] != '':
                    data = [{'id': '', 'text': 'Seleccione Comuna'}]
                    for i in Comuna.objects.filter(region_id=request.POST['id_reg']):
                        data.append({'id': i.id, 'text': i.nombre, 'data': i.toJson()})
            else:
                data['error'] = ' No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Registrar Institución'
        context['icon'] = 'fas fa-plus-circle'
        context['color_title'] = "text-primary text-bold"
        context['list_url'] = self.success_url
        context['entity'] = 'Instituciones'
        context['action'] = 'inst_add'
        return context


class InstitucionUpdateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, UpdateView):
    model = Institucion
    form_class = InstitucionForm
    template_name = 'institucion/create.html'
    success_url = reverse_lazy('redes:inst_list')
    permission_required = 'change_Institucion'
    url_redirect = success_url

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        self.object = self.get_object()
        # print(self.object.comuna.region.id)
        # self.object['id_reg'] = self.object.comuna.region.id
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'inst_edit':
                form = self.get_form()
                data = form.save(request.user)
            elif action == 'region_comuna':
                data = Institucion.objects.get(pk=request.POST['id']).toJson()
            else:
                data['error'] = ' No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Editar Institución'
        context['icon'] = 'fas fa-edit'
        context['color_title'] = "text-primary text-bold"
        context['list_url'] = self.success_url
        context['entity'] = 'Instituciones'
        context['action'] = 'inst_edit'
        return context


class InstitucionDeleteView(LoginRequiredMixin, ValidatePermissionRequiredMixin, DeleteView):
    model = Institucion
    permission_required = 'delete_Institucion'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            ins = Institucion.objects.get(pk=request.POST['id'])
            ins.estado = False
            ins.save()
            # pro.delete()
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)


class ProfesionalListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    # modelo
    model = Profesional
    # plantilla
    template_name = 'profesional/list.html'
    permission_required = 'view_Profesional'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'searchdata':
                data = []
                for i in Profesional.objects.all():
                    data.append(i.toJson())
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Listado de Profesionales'
        context['icon'] = 'fas fa-user-graduate'
        context['color_title'] = 'text-warning'
        # context['create_url'] = reverse_lazy('redes:pro_add')
        context['list_url'] = reverse_lazy('redes:pro_list')
        context['entity'] = 'Profesionales'
        context['form'] = ProfesionalForm
        context['action'] = 'add'
        return context


class ProfesionalCreateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    model = Profesional
    form_class = ProfesionalForm
    permission_required = 'add_Profesional'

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
            elif action == 'run_search':
                data = Profesional.objects.get(run_pro=_format_rut_bd(request.POST['run'])).toJson()
                print(data)
            else:
                data['error'] = ' No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     context['title'] = 'Registrar Profesional'
    #     context['icon'] = 'far fa-edit'
    #     context['color_title'] = 'text-primary'
    #     context['list_url'] = self.success_url
    #     context['entity'] = 'Profesionales'
    #     context['action'] = 'pro_add'
    #     return context


class ProfesionalUpdateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, UpdateView):
    model = Profesional
    form_class = ProfesionalForm
    permission_required = 'change_Profesional'

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        self.object = self.get_object()
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            print(request.POST)
            action = request.POST['action']
            if action == 'edit':
                form = self.get_form()
                data = form.save(request.user)
            else:
                data['error'] = ' No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     context['title'] = 'Editar Profesional'
    #     context['icon'] = 'far fa-edit'
    #     context['color_title'] = 'text-primary'
    #     context['list_url'] = self.success_url
    #     context['entity'] = 'Profesionales'
    #     context['action'] = 'pro_edit'
    #     return context


class ProfesionalDeleteView(LoginRequiredMixin, ValidatePermissionRequiredMixin, DeleteView):
    model = Profesional
    permission_required = 'delete_Profesional'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            pro = Profesional.objects.get(pk=request.POST['id'])
            pro.delete()
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)

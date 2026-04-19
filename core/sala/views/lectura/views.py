from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.shortcuts import redirect

from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import CreateView, ListView, DetailView
from django.contrib import messages

from core.sala.forms.lectura.forms import LecturaFalloForm, LecturaRegistroForm, LecturaFiltroForm
from core.sala.models.lectura.models import LecturaFallo
from core.login.mixin import ValidatePermissionRequiredMixin


from core.apiTribunal.util.feriados import Feriados
from core.apiTribunal.converters.date import DateConvert
from django.core.cache import cache

from core.user.models import User


#from core.sala.task import *


class LecturaFalloListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    # modelo
    model = LecturaFallo
    # plantilla
    template_name = 'lectura/list.html'
    permission_required = 'view_Lecturafallo'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            data = []
            action = request.POST['action']
            year = request.POST['year']
            if action == 'searchdata':
                for i in LecturaFallo.objects.filter(lectura_programada__year=year):
                    data.append(i.toJson())
            elif action == 'anular':
                id = request.POST['id']
                lectura = LecturaFallo.objects.get(pk=id)
                lectura.estado_lectura = 4
                lectura.user_lectura = request.user
                lectura.save()
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Libro de Lecturas de Fallo'
        context['icon'] = 'fa fa-book'
        context['color_title'] = 'text-success'
        context['create_url'] = reverse_lazy('sala:lectura_add_veredicto')
        context['list_url'] = reverse_lazy('sala:lectura_list')
        context['entity'] = 'Lecturas'
        context['formfilter'] = LecturaFiltroForm()
        #send_mail_task.delay()
        return context

class LecturaFalloCreateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    model = LecturaFallo
    form_class = LecturaFalloForm
    template_name = 'lectura/create.html'
    success_url = reverse_lazy('sala:lectura_list')
    permission_required = 'add_Lecturafallo'
    url_redirect = success_url

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        cache.clear()
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'add_lectura':
                form = self.get_form()
                data = form.save(request.user)
            else:
                data['error'] = ' No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Ingreso de Veredicto'
        context['list_url'] = self.success_url
        context['action'] = 'add_lectura'
        context['icon'] = 'fas fa-file-alt'
        context['entity'] = 'Lectura de Fallo'
        context['color_title'] = "text-primary text-bold"
        context['feriados'] = Feriados().obtener_fechas()['fechas']

        return context

class LecturaFalloDetailView(LoginRequiredMixin, ValidatePermissionRequiredMixin, DetailView):
    model = LecturaFallo

    template_name = 'lectura/view.html'
    success_url = reverse_lazy('sala:lectura_view')

    permission_required = 'view_Lecturafallo'

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        self.object = self.get_object()
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):

        try:
            lectura = LecturaFallo.objects.get(pk=int(request.POST['lectura_id']))
            if int(request.POST['estado']) == 2:
                lectura.lectura_real =  DateConvert(request.POST['lectura_real']).date_string_iso()
                lectura.sala_lectura_real = request.POST['sala_lectura_real']
            if int(request.POST['estado']) == 3:
                lectura.lectura_programada = DateConvert(request.POST['lectura_real']).date_string_iso()
                lectura.sala_programada = request.POST['sala_lectura_real']

            lectura.user_lectura = request.user
            lectura.estado_lectura = int(request.POST['estado'])
            lectura.save()
            messages.success(request, 'Registro actualizado correctamente')
        except Exception as e:
            msj = "Error al actualizar registro. En caso de persistir el problema, contacte al administrador del sistema"
            messages.error(request, msj)
        finally:
            return redirect('sala:lectura_view', pk=int(request.POST['lectura_id']))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Detalle Lectura Fallo'
        context['fallo'] = self.object.toJson()
        context['icon'] = 'fas fa-book-reader'
        context['entity'] = 'Fallo'
        context['form'] = LecturaRegistroForm()
        context['feriados'] = Feriados().obtener_fechas()['fechas']
        return context



import os

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse, HttpResponseRedirect, HttpResponse
from django.shortcuts import redirect
from django.template.loader import get_template
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import ListView, CreateView
# from weasyprint import HTML, CSS
HTML = None
CSS = None

from config import settings
from core.login.mixin import ValidatePermissionRequiredMixin
from core.sala.forms.asistencia.forms import CertificadoAsistenciaForm
from core.sala.models.asistencia.models import CertificaAsistencia


class AsistenciaListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    # modelo
    model = CertificaAsistencia
    # plantilla
    template_name = 'asistencia/list.html'
    permission_required = 'view_Asistencia'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            data = []
            action = request.POST['action']
            if action == 'datalist':
                for i in CertificaAsistencia.objects.all():
                    data.append(i.toJson())
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Certificados de Asistencia'
        context['icon'] = 'fas fa-certificate'
        context['color_title'] = 'text-info'
        context['create_url'] = reverse_lazy('sala:certificado_add')
        context['list_url'] = reverse_lazy('sala:certificado_list')
        context['entity'] = 'Certificado de Asistencia'

        #send_mail_task.delay()
        return context


class AsistenciaCreateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    # modelo
    model = CertificaAsistencia
    # plantilla
    template_name = 'asistencia/create.html'
    # permiso
    permission_required = 'add_Asistencia'
    #form
    form_class = CertificadoAsistenciaForm

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            data = []
            action = request.POST['action']
            if action == 'add':
                form = self.get_form()
                data = form.save(request.user)
                data = CertificaAsistencia.objects.last().toJson()
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Ingreso de Certificados de Asistencia'
        context['icon'] = 'fas fa-id-badge'
        context['color_title'] = 'text-primary'
        context['create_url'] = reverse_lazy('sala:certificado_add')
        context['list_url'] = reverse_lazy('sala:certificado_list')
        context['entity'] = 'Certificado de Asistencia'
        context['action'] = 'add'
        return context


class CertificadoPdfView(LoginRequiredMixin, View):

    def get(self, request, *args, **kwargs):
        try:
            template = get_template('asistencia/certificadopdf.html')
            context = {
                'cert': CertificaAsistencia.objects.get(pk=self.kwargs['pk']).toJson(),
                #'icon': '{}{}'.format(settings.MEDIA_URL, 'img/logo_march.png')
            }
            html = template.render(context)

            css_url = os.path.join(settings.BASE_DIR, 'static/lib/adminlte-3.1.0/plugins/bootstrap-4.6.0-dist/css/bootstrap.min.css')
            pdf = HTML(string=html, base_url=request.build_absolute_uri()).write_pdf(stylesheets=[CSS(css_url)])
            return HttpResponse(pdf, content_type='application/pdf')
        except:
            print("problemas")
        return HttpResponseRedirect(reverse_lazy('sala:certificado_list'))
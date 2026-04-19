import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

#import pywhatkit
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse, HttpResponse, HttpResponseRedirect
from django.template.loader import get_template, render_to_string
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView, CreateView, DetailView, UpdateView, View
from docxtpl import DocxTemplate
# from weasyprint import HTML, CSS
HTML = None
CSS = None

from config import settings
from core.apiTribunal.util.feriados import Feriados
from core.ninez.forms import DerivacionForm
from core.ninez.models import Derivacion
from core.login.mixin import ValidatePermissionRequiredMixin


# Lista de todos los plazo
class NinezListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    # modelo
    model = Derivacion
    # plantilla
    template_name = 'ninez/list.html'
    permission_required = 'view_Derivacion'

    # @method_decorator(login_required)
    # @method_decorator(csrf_exempt)
    # def dispatch(self, request, *args, **kwargs):
    #     return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']

            if action == 'searchdata':
                data = []
                for i in Derivacion.objects.all():
                    data.append(i.toJson())
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Listado de derivaciones a Mejor Niñez'
        context['icon'] = 'far fa-paper-plane'
        context['create_url'] = reverse_lazy('ninez:ninez_add')
        context['list_url'] = reverse_lazy('ninez:ninez_list')
        context['entity'] = 'Niñez'
        return context

class NinezMyListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    # modelo
    model = Derivacion
    # plantilla
    template_name = 'ninez/mylist.html'

    # @method_decorator(login_required)
    # @method_decorator(csrf_exempt)
    # def dispatch(self, request, *args, **kwargs):
    #     return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']

            if action == 'mylist':
                data = []
                for i in Derivacion.objects.filter(user_ct=request.user.id):
                    data.append(i.toJson())
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Mis derivaciones a Mejor Niñez'
        context['icon'] = 'far fa-paper-plane'
        context['create_url'] = reverse_lazy('ninez:ninez_add')
        context['list_url'] = reverse_lazy('ninez:ninez_mylist')
        context['entity'] = 'Niñez'
        return context

class NinezDetailView(LoginRequiredMixin, ValidatePermissionRequiredMixin, DetailView):
    model = Derivacion
    template_name = 'ninez/detail.html'
    permission_required = 'view_Derivacion'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Criterio de derivación a Mejor Niñez'
        context['icon'] = 'far fa-paper-plane'
        context['list_url'] = reverse_lazy('ninez:ninez_list')
        context['entity'] = 'Niñez'
        return context

class NinezCreateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, CreateView):
    model = Derivacion
    form_class = DerivacionForm
    template_name = 'ninez/create.html'
    success_url = reverse_lazy('ninez:ninez_mylist')
    # permission_required = 'user.add_user'
    url_redirect = success_url

    @method_decorator(csrf_exempt)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'ninez_add':
                form = self.get_form()
                data = form.save(request.user)
            else:
                data['error'] = ' No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Formulario - Derivación Mejor Niñez'
        context['icon'] = 'far fa-edit'
        context['color_title'] = 'text-primary'
        context['list_url'] = self.success_url
        context['entity'] = 'Derivacion'
        context['action'] = 'ninez_add'
        context['feriados'] = Feriados().obtener_fechas()['fechas']
        return context

class NinezUpdateView(LoginRequiredMixin, ValidatePermissionRequiredMixin, UpdateView):
    model = Derivacion
    form_class = DerivacionForm
    template_name = 'ninez/create.html'
    success_url = reverse_lazy('ninez:ninez_mylist')
    #permission_required = 'erp.change_client'
    url_redirect = success_url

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
                data['error'] = 'No ha ingresado a ninguna opción'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Edición de Derivación Mejor Niñez'
        context['entity'] = 'Niñez'
        context['list_url'] = self.success_url
        context['action'] = 'edit'
        context['feriados'] = Feriados().obtener_fechas()['fechas']
        return context

class NinezDeleteView(LoginRequiredMixin, ValidatePermissionRequiredMixin, View):

    def get(self, request, *args, **kwargs):
        data = {}
        try:
            Derivacion.objects.get(pk=self.kwargs['pk']).delete()
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data)

class NinezInvoicePdfView(LoginRequiredMixin, View):

    def get(self, request, *args, **kwargs):
        try:
            template = get_template('ninez/invoice.html')
            context = {
                'derivacion': Derivacion.objects.get(pk=self.kwargs['pk']),
                'icon': '{}{}'.format(settings.MEDIA_URL, 'img/logo_march.png')
            }

            html = template.render(context)

            css_url = os.path.join(settings.BASE_DIR, 'static/lib/adminlte-3.1.0/plugins/bootstrap-4.6.0-dist/css/bootstrap.min.css')
            pdf = HTML(string=html, base_url=request.build_absolute_uri()).write_pdf(stylesheets=[CSS(css_url)])
            return HttpResponse(pdf, content_type='application/pdf')
        except:
            print("problemas")
        return HttpResponseRedirect(reverse_lazy('ninez:ninez_mylist'))

class NinezDocxView(LoginRequiredMixin, View):

    def get(self, request, *args, **kwargs):
        try:

            response = HttpResponse(content_type='application/msword')
            response['Content-Disposition'] = 'attachment; filename="output.docx"'
            base_url = str(settings.BASE_DIR)
            asset_url = base_url + '/core/ninez/templates/ninez/derivacion.docx'

            tpl = DocxTemplate(asset_url)
            print(Derivacion.objects.get(pk=self.kwargs['pk']).toJson())
            context = {
                'derivacion': Derivacion.objects.get(pk=self.kwargs['pk']).toJson(),
            }
            tpl.render(context)
            tpl.save(response)
            return response
        except Exception as e:
             print("problemas" + str(e))
        return HttpResponseRedirect(reverse_lazy('ninez:ninez_mylist'))

# class NinezWhatsAppSendView(LoginRequiredMixin, View):
#
#     def get(self, request, *args, **kwargs):
#         data={}
#         try:
#             fono = f'+569{self.kwargs["phone"]}'
#             derivacion = Derivacion.objects.get(pk=self.kwargs['pk']).toJson()
#             #print(derivacion)
#             msj = f"C. técnic@: {derivacion['user_ct']['short_name']}\n"
#             msj += f"RIT: {derivacion['rit']}\n"
#             msj += f"fecha Aud. o Res.: {derivacion['fecha_documento']['human']}\n"
#             msj += f"N.N.A.: {derivacion['nna']}\n"
#             msj += f"Linea de Acción: {derivacion['linea_accion']}\n"
#             msj += f"Tipo Programa: {derivacion['tipo_programa']}\n"
#             msj += f"Programa sugerido: {derivacion['sugerencia']}\n"
#             msj += f"Objetivos de la medida: {derivacion['objetivos_medida']}\n"
#             msj += f"Complejidad: {derivacion['complejidad']}\n"
#             msj += f"plazo Intervencion: {derivacion['plazo_intervencion']}\n"
#             msj += f"plazo Informe: {derivacion['plazo_informe']}\n"
#             msj += "***Causales de derivación***\n"
#             for i in range(len(derivacion['causales'])):
#                 msj += f"\t{i+1}. {derivacion['causales'][i]['causal']}\n"
#             msj += "***Derechos de Vulneración***\n"
#             for i in range(len(derivacion['derechos_vulnerados'])):
#                 msj += f"\t{i + 1}. {derivacion['derechos_vulnerados'][i]['causal']}\n"
#             msj += "***Objetivos Generales***\n"
#             for i in range(len(derivacion['objetivos_generales'])):
#                 msj += f"\t{i + 1}. {derivacion['objetivos_generales'][i]['causal']}\n"
#             msj += "***Condiciones Individuales***\n"
#             if len(derivacion['condiciones_individuales'])>0:
#                 for i in range(len(derivacion['condiciones_individuales'])):
#                     msj += f"\t{i + 1}. {derivacion['condiciones_individuales'][i]['causal']}\n"
#             else:
#                 msj += f"\t No se indican\n"
#
#
#             #print(msj)
#             pywhatkit.sendwhatmsg_instantly(fono, msj)
#             #print("Successfully Sent!")
#
#         except Exception as e:
#             print("An Unexpected Error!")
#             print(str(e))
#             data['error'] = str(e)
#         return JsonResponse(data)

class NinezEmailSendView(LoginRequiredMixin, View):

    def get(self, request, *args, **kwargs):
        data={}
        try:
            mailServer = smtplib.SMTP(settings.EMAIL_HOST, settings.EMAIL_PORT)
            mailServer.starttls()
            mailServer.login(settings.EMAIL_HOST_USER, settings.EMAIL_HOST_PASSWORD)

            email_to = self.kwargs['email']
            # Construir el mensaje simple
            mensaje = MIMEMultipart("""Este es el mensaje de las narices""")
            mensaje['From'] = settings.EMAIL_HOST_USER
            mensaje['To'] = email_to
            mensaje['Subject'] = "Derivación a mejor niñez"

            content = render_to_string('ninez/send_email.html', {
                'derivacion' : Derivacion.objects.get(pk=self.kwargs['pk']).toJson(),

            })
            mensaje.attach(MIMEText(content, 'html'))

            mailServer.sendmail(settings.EMAIL_HOST_USER, email_to, mensaje.as_string())
            print("correo enviado correctamente")


        except Exception as e:
            print("An Unexpected Error!")
            print(str(e))
            data['error'] = str(e)
        return JsonResponse(data)

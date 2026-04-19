from django.contrib.auth.mixins import LoginRequiredMixin
from django.forms import modelformset_factory
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView, CreateView
from django.utils.decorators import method_decorator

from core.agenda.forms.apertura.forms import AperturaSalaForm, AgregarRITForm
from core.agenda.models import Criterio, Agenda, Bloque
from core.apiTribunal.converters.date import DateConvert
from core.apiTribunal.util.feriados import Feriados

from core.login.mixin import ValidatePermissionRequiredMixin


class AperturaViewForm(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    model = Agenda
    # form_class = AgregarRITForm
    template_name = 'apertura/apertura.html'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'search_day':
                data = []
                for i in Agenda.objects.filter(
                        fecha_audiencia=DateConvert(request.POST['fecha']).date_string_iso('%d-%m-%Y'),
                        sala=request.POST['sala']):
                    data.append(i.toJson())
            elif action == 'search_blocks':
                data = []
                for b in Bloque.objects.filter(criterio=request.POST['id_criterio']):
                    data.append(b.toJson())
            elif action == 'open_sala':
                try:
                    for n in range(0, len(request.POST.getlist('hora_inicio[]'))):
                        agenda = Agenda()
                        agenda.tipo_sala = request.POST['tipoCriterio']
                        agenda.sala = int(request.POST['criSala'])
                        agenda.fecha_audiencia = request.POST['criDia']
                        agenda.hora_inicial = request.POST.getlist('hora_inicio[]')[n]
                        agenda.cantidad_bloques = request.POST.getlist('nro_bloques[]')[n]
                        agenda.letras_rit = request.POST.getlist('letras_rit[]')[n]
                        agenda.tipos_audiencias = request.POST.getlist('tipos_audiencias[]')[n]
                        agenda.complejidad_juicio = request.POST.getlist('complejidad_juicio[]')[n]
                        agenda.clasificacion = request.POST.getlist('clasificacion[]')[n]
                        agenda.user_creation = request.user
                        agenda.ip_registro = self.get_client_ip(request)
                        agenda.save()
                except Exception as e:
                    data['error'] = str(e)
            elif action == 'add_rit':
                data = []
                # print(request.META.get('HTTP_X_FORWARDED_FOR'))
                # print(request.META.get("REMOTE_ADDR"))
                try:
                    agenda = Agenda.objects.get(pk=int(request.POST['id']))
                    if agenda.estado_bloque == 1:
                        agenda.rit = f"{request.POST['rit_0']}-{request.POST['rit_1']}-{request.POST['rit_2']}"
                        agenda.tipo_audiencia_prog = request.POST['tipo_audiencia_prog']
                        agenda.estado_bloque = 3
                        agenda.user_updated = request.user
                        agenda.ip_registro = self.get_client_ip(request)
                        agenda.save()
                    else:
                        data['error'] = "Bloque no disponible. Actualice la agenda"
                except Exception as e:
                    data['error'] = str(e)
            elif action == 'rem_rit':
                try:
                    agenda = Agenda.objects.get(pk=int(request.POST['id']))
                    if agenda.estado_bloque == 3:
                        agenda.rit = None
                        agenda.tipo_audiencia_prog = None
                        agenda.estado_bloque = 1
                        agenda.user_updated = None
                        agenda.ip_registro = self.get_client_ip(request)
                        agenda.save()
                    else:
                        data['error'] = "Error en la eliminación. Actualice la agenda"
                except Exception as e:
                    pass
            elif action == 'state_block':
                try:
                    agenda = Agenda.objects.get(pk=int(request.POST['id']))
                    if agenda.estado_bloque == 1:
                        agenda.estado_bloque = 4
                        agenda.ip_registro = self.get_client_ip(request)
                        agenda.save()
                    elif agenda.estado_bloque == 4:
                        agenda.estado_bloque = 1
                        agenda.ip_registro = self.get_client_ip(request)
                        agenda.save()
                    else:
                        data['error'] = "No se puede bloquear"
                except Exception as e:
                    data['error'] = str(e)
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['icon'] = 'fas fa-door-open'
        context['title'] = 'Gestión de Salas'
        context['entity'] = 'Agenda'
        # context['block_nro'] = Bloques().formateoDeBloques()
        context['feriados'] = Feriados().obtener_fechas()['fechas']
        context['criterios'] = [i.toJson() for i in Criterio.objects.all()]
        context['formOpen'] = AperturaSalaForm()
        context['formRIT'] = AgregarRITForm()
        # context['formset'] = CriteriosSalaFormSet(queryset=Agenda.objects.none())

        return context

    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip

from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.http import JsonResponse
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView, UpdateView

from core.admisibilidad.forms.causa.forms import AdmisibilidadJefeFiltroForm
from core.admisibilidad.forms.juez.forms import AdmisibilidadJuezForm
from core.admisibilidad.models import Admisibilidad, Proveedor
from core.login.mixin import ValidatePermissionRequiredMixin
from core.user.models import User



# Create your views here.


class AdmisibilidadCausaListView(LoginRequiredMixin, ValidatePermissionRequiredMixin, ListView):
    Model = Admisibilidad
    template_name = 'causa/list.html'
    success_url = reverse_lazy('admisibilidad:adm_causa')
    queryset = Admisibilidad.objects.all()
    permission_required = 'add_admisibilidad', 'view_admisibilidad', 'change_admisibilidad'

    def post(self, request, *args, **kwargs):
        data = {}
        try:
            action = request.POST['action']
            if action == 'list':
                estado_adm = int(request.POST['estado_adm'])
                prov = int(request.POST['proveedor'])
                print(prov)

                if prov != 0:
                    criterios = Q(proveedor_id=prov) & Q(proveido=False) & Q(estado_adm=estado_adm)
                else:
                    criterios = Q(proveido=False) & Q(estado_adm=estado_adm) #Q(proveido=False) & Q(estado_adm=estado_adm)
                data = []
                for i in Admisibilidad.objects.filter(criterios):
                    data.append(i.toJson())
                print(data)
            elif action == 'list_proveedor':
                data = []
                for p in Proveedor.objects.all().values('id', 'nro_rit', 'proveedor'):
                    p['proveedor'] = '' if p['proveedor'] == None else p['proveedor']
                    data.append(p)
            elif action == 'save_proveedor':
                proveedores = Proveedor.objects.all()
                for index, proveedor in enumerate(proveedores, start=1):
                    if request.POST.getlist('sel_proveedor[]')[index - 1] != '':
                        proveedor.proveedor_id = request.POST.getlist('sel_proveedor[]')[index - 1]
                        proveedor.user_estado = request.user
                        proveedor.save()
                #Proveedor.objects.bulk_update(proveedores, ['proveedor_id', 'user_estado'])
            elif action == 'distribucion':
                admisibilidades = Admisibilidad.objects.filter(estado_adm=5)
                for index, admisibilidad in enumerate(admisibilidades, start=1):
                    if request.POST.getlist('sel_distribucion[]')[index - 1] != '':
                        admisibilidad.proveedor_id = request.POST.getlist('sel_distribucion[]')[index - 1]
                        admisibilidad.estado_adm = 6
                        admisibilidad.estado_user = request.user
                        admisibilidad.save()
            elif action == 'reasignacion':
                admisibilidades = Admisibilidad.objects.filter(estado_adm=6, proveido=False)
                print(request.POST.getlist('sel_distribucion[]'))
                for index, admisibilidad in enumerate(admisibilidades, start=0):
                    if request.POST.getlist('sel_distribucion[]')[index - 1] != '':
                        admisibilidad.proveedor_id = request.POST.getlist('sel_distribucion[]')[index - 1]
                        admisibilidad.estado_user = request.user
                        admisibilidad.save()
                #Admisibilidad.objects.bulk_update(admisibilidades, ['proveedor_id','estado_adm', 'estado_user'])
            else:
                data['error'] = 'Ha ocurrido un error'
        except Exception as e:
            data['error'] = str(e)
        return JsonResponse(data, safe=False)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Admisibilidad - Bandeja de Distribución'
        context['color'] = 'info'
        context['color_title'] = 'text-info'
        context['icon'] = 'fas fa-filter'
        context['actionList'] = 'distribucion'
        context['list_url'] = self.success_url
        context['entity'] = 'Admisibilidad'
        context['proveedores'] = self.userProveedor()
        context['formfilter'] = AdmisibilidadJefeFiltroForm
        context['ritProveedor'] = [p for p in Proveedor.objects.values('proveedor_id', 'nro_rit')]
        return context

    def userProveedor(self):
        dp = []
        for p in User.objects.filter(unidad=1, is_active=1, cargo__range=[1, 5]):
            dp.append({'value': p.id, 'nombre': f"{p.first_name.split(' ')[0]} {p.last_name}"})
        dpo = sorted(dp, key=lambda x: x['nombre'])
        dpo.insert(0, {'value': '', 'nombre': 'Seleccione Proveedor'})
        return dpo

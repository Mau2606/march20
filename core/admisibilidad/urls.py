from django.urls import path

from core.admisibilidad.views.publico.views import *
from core.admisibilidad.views.juez.views import *
from core.admisibilidad.views.ct.views import *
from core.admisibilidad.views.causa.views import *
from core.admisibilidad.views.proveedor.views import *


app_name = 'admisibilidad'

urlpatterns = [
    path('publico/', AdmisibilidadAddListView.as_view(), name='adm_list'),


    # urls bandeja jueces
    path('juez/list/', AdmisibilidadJuezListView.as_view(), name='adm_juez'),
    path('juez/update/<int:pk>/', AdmisibilidadJuezUpdateView.as_view(), name='adm_juez_upd'),
    # urls cts
    path('ct/list/', AdmisibilidadCTListView.as_view(), name='adm_ct'),
    path('ct/update/<int:pk>/', AdmisibilidadCTUpdateView.as_view(), name='adm_ct_upd'),
    
    # urls Causa
    path('causa/list/', AdmisibilidadCausaListView.as_view(), name='adm_causa'),
    # url proveedor
    path('proveedor/list/', AdmisibilidadProveedorListView.as_view(), name='adm_proveedor'),
    # path('add/', PlazoCreateView.as_view(), name='plazo_add'),
    # path('update/<int:pk>/', PlazoUpdateView.as_view(), name='plazo_upd'),

    path('history/', AdmisibilidadHistoryListView.as_view(), name='adm_history'),

]
from django.urls import path, re_path
from core.agenda.views.criterio.views import *
from core.agenda.views.apertura.view import *
from core.agenda.views.solicitud.views import *
from core.agenda.views.manager.view import *


app_name = 'agenda'

urlpatterns = [
    # Criterio
    path('criterio/list/', CriterioListView.as_view(), name='criterio_list'),
    path('criterio/add/', CriterioCreateView.as_view(), name='criterio_add'),
    path('criterio/delete/<int:pk>/', CriterioDeleteView.as_view(), name='criterio_delete'),

    # Bloques
    path('blocks/list/<int:pk>', BlockListView.as_view(), name='block_list'),
    path('blocks/delete/<int:pk>/', BlockDeleteView.as_view(), name='block_delete'),

    # Aperturas
    path('apertura/rooms/', AperturaViewForm.as_view(), name='apertura_rooms'),

    #path('criterio/edit/<int:pk>/', CriterioCreateView.as_view(), name='criterio_edit'),

    # Solicitud Horas
    path('solicitud/horas/', SolicitudHoraView.as_view(), name='solicitud_horas'),

    # administrador
    path('manager/', ManagerView.as_view(), name='manager'),
    path('manager/apertura', AperturaViewForm.as_view(), name='manager_apertura'),
]
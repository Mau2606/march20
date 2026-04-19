from django.urls import path

from core.sala.views.asistencia.views import *
from core.sala.views.minuta.views import *
from core.sala.views.lectura.views import *


app_name = 'sala'

urlpatterns = [
    #minuta
    path('minuta/list/', MinutaListView.as_view(), name='minuta_list'),
    path('minuta/add/', MinutaCreateView.as_view(), name='minuta_add'),
    path('minuta/archivar/<int:pk>', MinutaArchivarView.as_view(), name='minuta_archivar'),
    path('minuta/eliminar/<int:pk>', MinutaEliminarView.as_view(), name='minuta_eliminar'),
    #lectura fallo
    path('list_lecturas/', LecturaFalloListView.as_view(), name='lectura_list'),
    path('add_veredicto/', LecturaFalloCreateView.as_view(), name='lectura_add_veredicto'),
    path('view_lectura/<int:pk>/', LecturaFalloDetailView.as_view(), name='lectura_view'),
    # certificados de asistencia
    path('certificado/list/', AsistenciaListView.as_view(), name='certificado_list'),
    path('certificado/add/', AsistenciaCreateView.as_view(), name='certificado_add'),
    path('certificado/pdf/<int:pk>/', CertificadoPdfView.as_view(), name='certificado_pdf'),



]
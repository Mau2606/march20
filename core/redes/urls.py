from django.urls import path

from core.redes.views import *


app_name = 'redes'

urlpatterns = [
    # Instituciones
    path('institucion/list/', InstitucionListView.as_view(), name='inst_list'),
    path('institucion/tabla/', BaseDatatableView.as_view(), name='inst_tabla'),
    path('institucion/add/', InstitucionCreateView.as_view(), name='inst_add'),
    path('institucion/update/<int:pk>/', InstitucionUpdateView.as_view(), name='inst_upd'),
    path('institucion/delete/', InstitucionDeleteView.as_view(), name='inst_del'),
    # Profesionales
    path('profesional/list/', ProfesionalListView.as_view(), name='pro_list'),
    path('profesional/add/', ProfesionalCreateView.as_view(), name='pro_add'),
    path('profesional/update/<int:pk>/', ProfesionalUpdateView.as_view(), name='pro_upd'),
    path('profesional/delete/', ProfesionalDeleteView.as_view(), name='pro_del'),
]
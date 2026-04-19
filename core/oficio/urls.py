from django.urls import path

from core.oficio.views import *

app_name = 'oficio'

urlpatterns = [
    path('list/', OficioListView.as_view(), name='list'),
    path('add/', OficioCreateView.as_view(), name='add'),
    path('delete/', OficioDeleteView.as_view(), name='delete'),
    path('list_juez2/', OficioJuezListView.as_view(), name='list_juez2'),
    path('add_juez2/', OficioJuezCreateView.as_view(), name='add_juez2'),
    path('upd_juez2/<int:pk>/', OficioJuezUpdateView.as_view(), name='upd_juez2'),
    path('del_juez2/<int:pk>/', OficioJuezDeleteeView.as_view(), name='del_juez2'),
]
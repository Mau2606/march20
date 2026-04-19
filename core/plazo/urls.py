from django.urls import path

from core.plazo.views import *


app_name = 'plazo'

urlpatterns = [
    path('list/', PlazoListView.as_view(), name='plazo_list'),
    path('mylist/', MisPlazosListView.as_view(), name='plazo_mylist'),
    path('add/', PlazoCreateView.as_view(), name='plazo_add'),
    path('update/<int:pk>/', PlazoUpdateView.as_view(), name='plazo_upd'),

]
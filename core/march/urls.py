from django.urls import path
from core.march.views import DashboardView

app_name = 'march'

urlpatterns = [
    # home
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
]
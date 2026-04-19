from django.urls import path

from core.ninez.views import *


app_name = 'ninez'

urlpatterns = [
    path('list/', NinezListView.as_view(), name='ninez_list'),
    path('mylist/', NinezMyListView.as_view(), name='ninez_mylist'),
    path('add/', NinezCreateView.as_view(), name='ninez_add'),
    path('detail/<int:pk>/', NinezDetailView.as_view(), name='ninez_detail'),
    path('update/<int:pk>/', NinezUpdateView.as_view(), name='ninez_update'),
    path('delete/<int:pk>/', NinezDeleteView.as_view(), name='ninez_delete'),
    path('invoice/pdf/<int:pk>/', NinezInvoicePdfView.as_view(), name='ninez_invoice_pdf'),
    path('invoice/docx/<int:pk>/', NinezDocxView.as_view(), name='ninez_invoice_docx'),
    #path('send/whatsapp/<int:pk>/<str:phone>', NinezWhatsAppSendView.as_view(), name='ninez_whatsapp'),
    path('send/email/<int:pk>/<str:email>', NinezEmailSendView.as_view(), name='ninez_email'),
]
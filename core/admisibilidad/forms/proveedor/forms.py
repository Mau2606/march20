import datetime

from django import forms

from core.admisibilidad.models import Proveedor
from core.user.models import User

class AdmisibilidadProFiltroForm(forms.Form):
    filtroEstado = forms.ChoiceField(
        choices=[(0, "Pendiente"), (1, "Realizada")],
        initial=0,
        label='Estado',
        widget=forms.Select(
            attrs={
                'class': 'form-control form-control-sm',
                #'onchange': "this.form.submit()"
            }
        )
    )

    filtroProveedor = forms.ChoiceField(
        choices=[(0, 'Seleccione Proveedor')] + [(p.id, p.get_full_name()) for p in User.objects.filter(unidad=1, is_active=True).order_by('first_name')],
        label='Proveedor',
        initial=0,
        widget=forms.Select(
            attrs={
                'class': 'form-control form-control-sm',
                # 'onchange': "this.form.submit()"
            }
        )
    )

import datetime

from django import forms

from core.admisibilidad.models import Proveedor
from core.user.models import User


class AdmisibilidadJefeFiltroForm(forms.Form):
    filtroEstadoAdm = forms.ChoiceField(
        choices=[(5, "Por derivar"), (6, "Derivado")],
        initial=5,
        label='Estado',
        widget=forms.Select(
            attrs={
                'class': 'form-control form-control-sm',
                # 'onchange': "this.form.submit()"
            }
        )
    )

    filtroProveedor = forms.ChoiceField(
        choices=[(0, 'Todos')] + [(p.id, p.get_full_name()) for p in
                                                 User.objects.filter(unidad=1, is_active=True).order_by('first_name')],
        label='Proveedor',
        initial=0,
        widget=forms.Select(
            attrs={
                'class': 'form-control form-control-sm',
                # 'onchange': "this.form.submit()"
            }
        )
    )

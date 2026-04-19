from django import forms
from django.forms import ModelForm, Form

from core.sala.models.asistencia.models import CertificaAsistencia


#
# class MinutaFiltroEstado(Form):
#     filtroEstado = forms.ChoiceField(
#         choices=[(1,'Vigente'),(2, 'Archivada')],
#         initial=1,
#         label='Estado',
#         widget= forms.Select(
#             attrs = {
#                 'class': 'form-control form-control-sm',
#             }
#         )
#
#
#
#     )

class CertificadoAsistenciaForm(ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    class Meta:
        model = CertificaAsistencia
        exclude = ['funcionario', 'fecha_add', 'fecha_upd']

        widgets = {
            'run_certificado': forms.TextInput(
                attrs={
                    'placeholder': 'Ingrese RUN',
                    'maxLength': '12',
                    'class': 'form-control',
                    #'style': 'width:100%',
                    'autocomplete': 'off',
                },
            ),
            'nombres_certificado': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    #'style': 'width:35%',
                    'autocomplete': 'off',
                }
            ),
            'rit_certificado': forms.TextInput(
                attrs={
                    'placeholder': 'EJ: C-9999-2020',
                    'maxLength': '12',
                    'class': 'form-control text-uppercase',
                    #'style': 'width:35%',
                    'autocomplete': 'off',
                    'pattern': '[ACEFIMPRSTVWXZacefimprstvwxz]-([1-9]{1})([0-9]{0,4})-(20[0-2][0-9])',
                    'title' : "el RIT no tiene un formato válido"
                },
            ),
            'hora_retiro': forms.TimeInput(
                attrs={
                    'placeholder': '13:46',
                    'class': 'form-control',
                    'autocomplete': 'off',
                    'maxlength': 5,
                    'pattern': '(0[0-9]|1[0-9]|2[0-3]):[0-5][0-9]',
                },
            ),
            'presentado': forms.Select(
                attrs={
                    'class': 'form-control',
                    #'style': 'width:35%',
                }
            ),

            'otro': forms.TextInput(

                attrs={
                    'class': 'form-control text-uppercase',
                }
            ),

        }

    def save(self, usuario, commit=True):
        data = {}
        form = super()
        try:
            if form.is_valid():
                ca = form.save(commit=False)
                ca.funcionario = usuario
                ca.save()
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data

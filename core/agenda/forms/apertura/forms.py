from django import forms
from django.forms import modelformset_factory

from core.agenda.models import Agenda
from core.apiTribunal.choices.choices_lecturas import OpSala
from core.apiTribunal.forms.rit import RitWidget


class AperturaSalaForm(forms.Form):
    fecha = forms.DateField(
        label='Seleccione Fecha',
        widget=forms.TextInput(
            attrs={
                'placeholder': 'DD/MM/AAAA',
                'class': 'form-control form-control-sm  bg-white text-primary',
                # 'style': 'width:100%',
                'id': 'fecha_audiencia',
                'autocomplete': 'off'
            }
        )
    )

    sala = forms.ChoiceField(
        required=True,
        label='Seleccione Sala',
        choices=OpSala.choices,
        widget=forms.RadioSelect(
            attrs={
                # 'class': 'form-control form-control-sm'
            }
        )
    )

# class AgregarRITForm(forms.Form):
#     rit = RitWidget()
#
#     tipo_audiencia = forms.ChoiceField(
#         label='Tipo de Audiencia',
#         choices=[(1, 'Preparatoria'), (2, 'Juicio'), (3, 'Especial'), (4, 'Revisión'), (5, 'Radicada')],
#         widget=forms.Select(
#             attrs={
#                 'class': 'form-control form-control-sm',
#                 'id': 'tipo_audiencia',
#                 'autocomplete': 'off'
#             }
#         )
#     )
class AgregarRITForm(forms.ModelForm):
    class Meta:
        model = Agenda
        fields = 'rit', 'tipo_audiencia_prog'
        widgets = {
            'rit': RitWidget(
                attrs={
                    'required': True
            }),

            'tipo_audiencia_prog': forms.Select(

                attrs={
                    'class': 'form-control form-control-sm',
                    'required': True
                },

            ),
        }
# class CriteriosSalaForm(forms.ModelForm):
#     class Meta:
#         model = Agenda
#         fields = ['hora_inicial', 'cantidad_bloques', 'letras_rit', 'tipos_audiencias', 'complejidad_juicio',
#                   'clasificacion', 'fecha', 'tipo_sala', 'sala']
#         exclude = ('rit', 'estado', 'user', 'history')
#
#         widgets = {
#             #'hora_inicial': forms.TextInput(),
#             #'cantidad_bloques': forms.TextInput(),
#             'letras_rit': forms.TextInput(),
#             'tipos_audiencias': forms.TextInput(),
#             'complejidad_juicio': forms.TextInput(),
#             'clasificacion': forms.TextInput(),
#             #'fecha': forms.TextInput(),
#             #'tipo_sala': forms.TextInput(),
#             #'sala': forms.TextInput(),
#         }
#
#
# CriteriosSalaFormSet = modelformset_factory(
#     Agenda,
#     form=CriteriosSalaForm,
#     fields=('hora_inicial', 'cantidad_bloques', 'letras_rit', 'tipos_audiencias', 'complejidad_juicio',
#             'clasificacion', 'fecha', 'tipo_sala', 'sala'),
#     extra=1)


    # def save(self, usuario, commit=True):
    #     data = {}
    #     form = super()
    #     try:
    #         if form.is_valid():
    #             a = form.save(commit=False)
    #             print(a)
    #             # agenda = Agenda.objects.get(pk=a.id)
    #             # agenda.rit = a.rit
    #             # agenda.tipo_audiencia_prog = a.tipo_audiencia_prog
    #             # agenda.user_updated = usuario
    #             # agenda.estado_bloque = 3
    #             # agenda.save()
    #         else:
    #             data['error'] = form.errors
    #     except Exception as e:
    #         data['error'] = str(e)
    #     return data

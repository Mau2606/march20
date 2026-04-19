from django import forms

from core.apiTribunal.choices.choices_plazos import OptionsState
from core.apiTribunal.converters.date import DateConvert
from core.apiTribunal.forms.rit import RitWidget
from core.plazo.models import Plazo


class PlazoForm(forms.ModelForm):
    # rango_fechas = forms.CharField(
    #     required=True,
    #     label='Fecha de Ingreso - Fecha de Revisión',
    #     widget=forms.TextInput(
    #         attrs={
    #             'class': 'form-control float-right'
    #         }
    #     )
    # )

    class Meta:
        model = Plazo
        fields = 'rit', 'tipo', 'otro', 'fecha_revision',  # 'rango_fechas'  , 'fecha_ingreso'
        exclude = ['ingresado_por', 'fecha_ingreso', 'revisado_por', 'estado', 'fecha_revisada', 'fecha_add',
                   'fecha_upd']
        widgets = {

            'rit': RitWidget(),

            'tipo': forms.Select(
                attrs={
                    'class': 'form-control',
                    'required': 'true'
                },
            ),
            'otro': forms.TextInput(
                attrs={
                    'placeholder': 'Escriba su plazo',
                    'maxLength': '100',
                    'class': 'form-control otro',
                    'autocomplete': 'off',
                    'style': 'display:none;'
                },
            ),
            # 'fecha_ingreso': forms.TextInput(
            #     attrs={
            #         'placeholder': 'DD/MM/AAAA',
            #         'class': 'form-control form-control-border border-width-2 datetimepicker-input',
            #         'data-target' : "#dtp_ingreso",
            #         'data-toggle' : "datetimepicker",
            #         'style': 'width:100%',
            #         'autocomplete': 'off'
            #     },
            # ),
            'fecha_revision': forms.TextInput(
                attrs={
                    'placeholder': 'DD/MM/AAAA',
                    'class': 'form-control text-right',
                    'id': 'fecha_revision',
                    'autocomplete': 'off',
                    'width': '262.33'
                },
            ),
        }

    # def clean_rango_fechas(self):
    #     data = self.cleaned_data.get('rango_fechas')
    #     fechas = data.split("-")
    #     fecha_ingreso = DateConvert(fechas[0].strip()).date_string_iso()
    #     fecha_revision = DateConvert(fechas[1].strip()).date_string_iso()
    #     return [fecha_ingreso, fecha_revision]

    def save(self, usuario, commit=True):
        print("save")
        data = {}
        form = super()

        try:
            if form.is_valid():
                p = form.save(commit=False)
                p.ingresado_por = usuario
                # p.fecha_ingreso = self.cleaned_data['rango_fechas'][0]
                # p.fecha_revision = self.cleaned_data['rango_fechas'][1]
                p.save()
        except Exception as e:
            data['error'] = str(e)
        return data


class PlazoFiltroForm(forms.Form):
    filtroEstado = forms.ChoiceField(
        choices=OptionsState.choices,
        initial=1,
        label='Estado',
        widget=forms.Select(
            attrs={
                'class': 'form-control form-control-sm',
            }
        )

    )

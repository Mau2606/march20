from django import forms
from datetime import date
from django.forms import Form, ModelChoiceField, Select, ChoiceField
from .models import UTM
from core.redes.models import Comuna, Institucion
from core.apiTribunal.validations.validators import generarte_year


class UTMCalculatorForm(Form):
    radioUTM = forms.CharField(label='Convertir a', initial=1,
                               widget=forms.RadioSelect(
                                   choices=[(1, 'Dinero a UTM'), (2, 'UTM a dinero')],
                                   attrs={
                                       'class': 'btn-check text-center',
                                       #'style': 'text-align: center;'
                                   },
                               )
                               )
    MoneyToUTM = forms.IntegerField(min_value=1, label='Ingrese dinero EJ: 337000',
                                    widget=forms.NumberInput(
                                        attrs={
                                            'class': 'rounded-0 rounded-start form-control text-center',
                                            'placeholder': 'Ingrese dinero EJ: 337000',
                                            'aria-label': "Ingrese dinero EJ: 337000",
                                            'aria-describedby': "basic-wallet",
                                            'min': '1',
                                            'max': '15000000',
                                            'pattern' : "^[-/d]/d*$"

                                        }
                                    )
                                    )
    UTMToMoney = forms.DecimalField(label='Ingrese UTM EJ: 2,50',
                                    max_digits=9, decimal_places=2, min_value=1.00,
                                    widget=forms.NumberInput(
                                        attrs={
                                            'class': 'rounded-0 rounded-start form-control text-center',
                                            'placeholder': 'Ingrese UTM EJ: 2,50',
                                            'aria-label': "Ingrese UTM EJ: 2,50",
                                            'aria-describedby': "basic-wallet",
                                            'max': '1000.00',
                                        }
                                    )
                                    )


class IMRMForm(Form):
    selectIMRM = ChoiceField(
        label='IMRM',
        widget=Select(
            attrs={
                'class': 'form-select m-2',
                'style': 'width:100%'
            },
        )
    )
    yearUTM = ChoiceField(
        # queryset=[(2021,2021), (2022,2022)],
        choices=generarte_year(2021),
        initial=date.today().year,
        # empty_label='Seleccione Año',

        label='Año',
        widget=Select(
            attrs={
                'class': 'form-select m-2',
                'style': 'width:100%'
            },
        )
    )

    monthUTM = ModelChoiceField(
        queryset=UTM.objects.none(),
        label='Mes',
        widget=Select(attrs={
            'class': 'form-select m-2',
            'style': 'width:100%'
        }))

class ComunaForm(forms.Form):
    comunas = ModelChoiceField(
        queryset=Comuna.objects.all().order_by('nombre'),
        empty_label='Seleccione Comuna',
        label='',
        widget=Select(attrs={
            'class': 'form-select form-select-lg ',
            'style': 'width:100%'
        })
    )

class InstitucionForm(forms.Form):
    inst = ModelChoiceField(
        queryset=Institucion.objects.all().order_by('nombre'),
        empty_label='Seleccione Institución',
        label='',
        widget=Select(attrs={
            'class': 'form-select form-select-lg ',
            'style': 'width:100%'
        })
    )

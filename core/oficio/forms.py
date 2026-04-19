from datetime import datetime, date

from django.forms import ModelForm, Form, ChoiceField, Select, TextInput, RadioSelect
from django import forms

from core.redes.models import Institucion
from core.user.models import User
from core.apiTribunal.validations.validators import generarte_year
from core.oficio.models import Oficio, OficioJuez
from core.apiTribunal.choices.choices_oficios import OpcionesFormaEnvio

HOY = datetime.now()


class OficioFiltroForm(Form):
    filtroYear = ChoiceField(
        choices=generarte_year(year_initial=2017),
        initial=HOY.year,
        label='Año',
        widget=Select(
            attrs={
                'class': 'form-control form-control-sm',
                #'onChange':'form.submit()'
            }
        )

    )

    selectTribunal = ChoiceField(
        choices=[(1, "Primero"),
                 (2, "Segundo")],
        initial=1,
        label='Tribunal',
        widget=Select(
            attrs={
                'class': 'form-control form-control-sm',
                #'onChange': 'form.submit()'
            }
        )
    )


class OficioForm(ModelForm):
    def __init__(self, *args, **kwargs):
        super(OficioForm, self).__init__(*args, **kwargs)
        self.fields['juez'].choices = [('', 'Seleccione Juez')] + [(j.id, j.nombres) for j in OficioJuez.objects.filter(activo=True).order_by('nombres')]

    class Meta:
        model = Oficio
        exclude = ['numero', 'fecha_ingreso', 'estado', 'user', 'history']

        widgets = {

            'tribunal': Select(
                attrs={
                    'class': 'form-control form-control-sm',
                },
            ),

            'rit': TextInput(
                attrs={
                    'placeholder': 'EJ: C-9999-2020',
                    'maxLength': '12',
                    'class': 'form-control form-control-sm',
                    'autocomplete': 'off',
                    'pattern': '[ACEFIMPRSTVWXZacefimprstvwxz]-([1-9]{1})([0-9]{0,4})-(20[0-2][0-9])',
                    'title': "el RIT no tiene un formato válido"
                },
            ),

            'institucion': TextInput(
                attrs={
                    'class': 'form-control text-uppercase form-control-sm',
                    'autocomplete': 'off'
                },
            ),

            'motivo': TextInput(
                attrs={
                    'class': 'form-control text-uppercase form-control-sm',
                    'autocomplete': 'off'
                },
            ),

            'juez': Select(

                attrs={
                    'class': 'form-control form-control-sm',
                    #'required': True

                },

            ),

            'forma_envio': Select(
                attrs={
                    'class': 'form-control form-control-sm',
                    'required': True
                },
            )

        }

    def save(self, usuario, commit=True):
        data = {}

        form = super()
        try:
            if form.is_valid():
                #print("valid")
                o = form.save(commit=False)
                o.user = usuario
                numero = Oficio.objects.filter(tribunal=o.tribunal, fecha_ingreso__year=HOY.year).count() + 1
                o.numero = str(numero) + '-' + str(HOY.year)
                o.save()
                data['ok'] = Oficio.objects.get(id=str(o)).toJson()
                #print(data['ok'])
                inst = Institucion.objects.filter(nombre=o.institucion)
                data['institucion'] = inst[0].toJson() if len(inst) > 0  else ''

            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data


class OficioJuezForm(ModelForm):
    def __init__(self, *args, **kwargs):
        super(OficioJuezForm, self).__init__(*args, **kwargs)


    class Meta:
        model = OficioJuez
        exclude = ['fecha_created', 'user_created', 'fecha_updated', 'user_updated']

        widgets = {

            'nombres': TextInput(
                attrs={
                    'class': 'form-control text-uppercase form-control',
                    'autocomplete': 'off'
                },
            ),

            'apellido1': TextInput(
                attrs={
                    'class': 'form-control text-uppercase form-control',
                    'autocomplete': 'off'
                },
            ),

            'apellido2': TextInput(
                attrs={
                    'class': 'form-control text-uppercase form-control',
                    'autocomplete': 'off'
                },
            ),
            'activo': forms.CheckboxInput(
                attrs={
                    'class': 'custom-control-input',
                },
            ),
        }

    def save(self, usuario, commit=True):
        data = {}
        form = super()
        try:
            if form.is_valid():
                oj = form.save(commit=False)
                if oj.pk is None:
                    oj.user_created = usuario
                    oj.user_updated = usuario
                else:
                    oj.user_updated = usuario
                oj.save()
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data






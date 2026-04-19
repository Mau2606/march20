import datetime

from django import forms

from core.admisibilidad.models import Admisibilidad
from core.apiTribunal.forms.rit import RitWidget
from core.apiTribunal.validations.validators import generarte_year


class AdmisibilidadFiltroForm(forms.Form):
    filtroYear = forms.ChoiceField(
        choices=generarte_year(year_initial=2023),
        initial=datetime.date.year,
        label='Año',
        widget=forms.Select(
            attrs={
                'class': 'form-control form-control-sm',
            }
        )
    )
    filtroMateria = forms.ChoiceField(
        choices=[('', 'Todas'), ('F', 'VIF'), ('P', 'Protección'), ('I', 'Infractor de Ley')],
        required=False,
        label='Materia',
        initial='',
        widget=forms.Select(
            attrs={
                'class': 'form-control form-control-sm',
            }
        )
    )
    filtroDate = forms.DateField(
        label="Fecha",
        widget=forms.DateInput(
            attrs={
                'class': 'form-control form-control-sm',
            }
        )
    )


class AdmisibilidadForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(AdmisibilidadForm, self).__init__(*args, **kwargs)
        # self.fields['user_juez'].choices = [('','Seleccione Juez')] + [(j.id, j.get_full_name()) for j in User.objects.filter(unidad=8, is_active=True).order_by('first_name')]

    class Meta:
        model = Admisibilidad
        exclude = ['juez', 'indicaciones_juez', 'ct', 'sugerencias', 'prioridad', 'proveido',
                   'proveedor', 'estado_adm', 'estado_user', 'date_add', 'date_upd', 'history']
        widgets = {

            'rit': RitWidget(tipo=2),

            'forma_ingreso': forms.Select(
                attrs={
                    'class': 'form-control form-control-sm',
                    'style': 'width:11rem',
                    'required': 'true'
                },
            ),
            'evaluacion_puig': forms.Select(
                attrs={
                    'class': 'form-control form-control-sm',
                    'style': 'width:11rem',
                    'required': 'true'
                },
            ),
            'notas_publico': forms.Textarea(
                attrs={
                    'placeholder': 'Agregar alguna observación',
                    'class': 'form-control form-control-sm',
                    'rows': '3',
                    'autocomplete': 'off'
                },
            ),
        }

    def save(self, usuario, commit=True):
        data = {}
        form = super()

        try:
            if form.is_valid():
                a = form.save(commit=False)
                a.estado_user = usuario
                a.juez = usuario
                a.save()
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data


class AdmisibilidadJuezForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(AdmisibilidadForm, self).__init__(*args, **kwargs)

    class Meta:
        model = Admisibilidad
        exclude = ['juez', 'notas_publico', 'forma_ingreso', 'evaluacion_puig', 'ct', 'sugerencias', 'prioridad', 'proveido',
                   'proveedor', 'estado_adm', 'estado_user', 'date_add', 'date_upd', 'history']
        widgets = {

            'rit': forms.TextInput(),

            'indicaciones_juez': forms.Textarea(
                attrs={
                    'placeholder': 'Anotar instrucciones para proveedor',
                    'class': 'form-control form-control-sm',
                    'rows': '3',
                    'autocomplete': 'off',
                    'required': 'true'
                },
            ),
        }

    def save(self, usuario, commit=True):
        data = {}
        form = super()

        try:
            if form.is_valid():
                a = form.save(commit=False)
                a.estado_user = usuario
                a.save()
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data
import datetime

from django import forms

from core.apiTribunal.forms.rit import RitWidget
from core.sala.models.lectura.models import LecturaFallo
from core.user.models import User
from core.apiTribunal.validations.validators import generarte_year



class LecturaFalloForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(LecturaFalloForm, self).__init__(*args, **kwargs)
        self.fields['user_juez'].choices = [('','Seleccione Juez')] + [(j.id, j.get_full_name()) for j in User.objects.filter(unidad=8, is_active=True).order_by('first_name')]

    class Meta:
        model = LecturaFallo
        fields = 'rit_lectura', 'fecha_veredicto', 'sala_veredicto', 'user_juez', 'lectura_programada', 'hora_programada', 'sala_programada'
        exclude = ['user_veredicto', 'lectura_real', 'sala_lectura_real', 'user_lectura',
                   'estado_lectura', 'fecha_created', 'fecha_updated']
        widgets = {

            'rit_lectura': RitWidget(),

            'fecha_veredicto': forms.TextInput(

                attrs={
                    'placeholder': 'DD/MM/AAAA',
                    'class': 'form-control',
                    'id': 'fecha_veredicto',
                    # 'style': 'width:100%',
                    'autocomplete': 'off'
                },
            ),
            'sala_veredicto': forms.Select(
                attrs={
                    'class': 'form-control',
                    'style': 'width:100%',
                    'required': 'true'
                },
            ),
            'lectura_programada': forms.TextInput(
                attrs={
                    'placeholder': 'DD/MM/AAAA',
                    'class': 'form-control',
                    # 'style': 'width:100%',
                    'id': 'lectura_programada',
                    'autocomplete': 'off'
                },
            ),
            'sala_programada': forms.Select(
                attrs={
                    'class': 'form-control',
                    'style': 'width:100%',
                    'required': 'true'
                },
            ),
            'hora_programada': forms.TimeInput(
                attrs={
                    # 'placeholder': 'DD/MM/AAAA',
                    'class': 'form-control',
                    # 'style': 'width:100%',
                    'autocomplete': 'off'
                },
            ),
            'user_juez': forms.Select(
                attrs={
                    'class': 'form-control',
                    'style': 'width:100%',
                    'required': 'true'
                },

            ),
        }

    def clean(self):
        cleaned_data = super().clean()
        fecha_ini = cleaned_data.get('fecha_veredicto')
        fecha_fin = cleaned_data.get('lectura_programada')

        print( fecha_ini , fecha_fin)

        if fecha_ini > fecha_fin:
            print("pasa el if")
            self.add_error('fecha_veredicto', 'La fecha de veredicto no puede ser mayor a la fecha lectura')

        return cleaned_data


    def save(self, usuario, commit=True):
        data = {}
        form = super()

        try:
            if form.is_valid():
                l = form.save(commit=False)
                if not LecturaFallo.objects.filter(rit_lectura=l.rit_lectura, estado_lectura__lte=2).exists():
                    l.user_veredicto = usuario
                    l.save()
                else:
                    data['error'] = f'La causa RIT {l.rit_lectura} registra lectura pendiente'
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data


class LecturaRegistroForm(forms.ModelForm):
    estado = forms.ChoiceField(
        required=True,
        choices=[(2,'Leída'),(3,'Prorrogada')],
        initial= 2,
        widget=forms.RadioSelect(
            attrs={
                'class': 'custom-control-input'
            },

        )
    )

    class Meta:
        model = LecturaFallo
        fields = 'estado', 'lectura_real', 'sala_lectura_real', 'id'
        exclude = ['user_veredicto', 'user_lectura', 'estado_lectura', 'fecha_created', 'fecha_updated',
                   'rit_lectura', 'fecha_veredicto', 'sala_veredicto', 'user_juez', 'lectura_programada',
                   'hora_programada', 'sala_programada']

        widgets = {
            'lectura_real': forms.TextInput(

                attrs={
                    'placeholder': 'DD/MM/AAAA',
                    'class': 'form-control form-control-border border-width-2',
                    'id': 'fecha_veredicto',
                    # 'style': 'width:100%',
                    'autocomplete': 'off',
                    'required':'true'

                },
            ),
            'sala_lectura_real': forms.Select(
                attrs={
                    'class': 'form-control form-control-border border-width-2',
                    'style': 'width:100%',
                    'required': 'true'
                },
            ),
        }

class LecturaFiltroForm( forms.Form):
    filtroyear = forms.ChoiceField(
        choices=generarte_year(year_initial=2018),
        initial=datetime.date.year,
        label='Año',
        widget= forms.Select(
            attrs = {
                'class': 'form-control form-control-sm',
            }
        )



    )

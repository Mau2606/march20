from django import forms

from core.agenda.models import Criterio, Bloque
from core.apiTribunal.converters.date import Bloques
from core.apiTribunal.forms.rit import RitField


class CriterioForm(forms.ModelForm):
    class Meta:
        model = Criterio
        exclude = ('creado_por', 'fecha_creacion')

    def save(self, usuario, commit=True):
        data = {}
        form = super()
        try:
            if form.is_valid():
                m = form.save(commit=False)
                m.creado_por = usuario
                m.save()
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data


class BlockForm(forms.ModelForm):
    class Meta:
        model = Bloque
        fields = '__all__'
        # fields = ('hora_inicio', 'nro_bloques')
        # exclude = ('criterio',)

        widgets = {
            'criterio': forms.Select(),

            'hora_inicio': forms.Select(
                choices=Bloques().blockSelectFormat(),
                attrs={
                    'class': 'form-control',
                    'style': 'width:100%',
                },
            ),
            'nro_bloques': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'style': 'width:100%',
                    'min': 1,
                    'max': 28,
                },
            ),
        }

    def save(self, commit=True):
        data = {}
        form = super()
        try:
            if form.is_valid():
                b = form.save(commit=False)
                b.save()
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data


class SolicitudHoraForm(forms.Form):
    rit_solicitud = RitField(label='Rit')

    radicada = forms.ChoiceField(
        required=True,
        label='Radicada?',
        choices=[('no', 'No'), ('si', 'Si')],
        initial='no',
        widget=forms.RadioSelect(
            attrs={
                # 'class': 'form-control'
            }
        )
    )
    tipo_audiencia = forms.ChoiceField(
        required=True,
        label='Tipo de Audiencia',
        choices=[('AP', 'Audiencia Preparatoria'), ('AJ', 'Audiencia de Juicio'),
                 ('AC', 'Audiencia Concentrada (DIV. C. A.)'),
                 ('AE', 'Audiencia Especial'), ('ARP', 'Audiencia Revisión')],
        widget=forms.Select(
            attrs={
                'class': 'form-control float-right form-control-border border-width-2'
            }
        )
    )

    tipo_complejidad = forms.ChoiceField(
        required=True,
        label='Complejidad',
        choices=[('NA', 'No Aplica'), ('FACIL', 'Fácil'), ('SC', 'Semi-Complejo'), ('C', 'Complejo')],
        widget=forms.Select(
            attrs={
                'class': 'form-control float-right form-control-border border-width-2'
            }
        )
    )

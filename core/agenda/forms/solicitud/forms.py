from django import forms

from core.apiTribunal.choices.choices import tiposAudiencias, complejidadJuicio, tiposClasificacion
from core.apiTribunal.forms.rit import RitField
from core.user.models import User


class SolicitudHoraForm(forms.Form):
    rit_solicitud = RitField(
        label = 'RIT',

    )

    tipo_audiencia = forms.ChoiceField(
        label = 'Tipo de Audiencia',
        choices = tiposAudiencias(),
        widget=forms.RadioSelect(
            attrs={
                'class': 'form-control-sm'
            }
        )
    )

    # si es C-V
    complejidad_juicio = forms.ChoiceField(
        label = 'Complejidad del Juicio',
        choices = complejidadJuicio(),
        initial='no aplica',
        widget=forms.RadioSelect(
            attrs={
                'class': 'form-control-sm'
            }
        )
    )
    # si es C-V para prep y juicio
    tipo_abogado = forms.ChoiceField(
        label = 'Tipo Abogado',
        choices=tiposClasificacion(),
        initial='no aplica',
        widget=forms.RadioSelect(
            attrs={
                'class': 'form-control-sm'
            }
        )
    )

    # si es preparatoria
    not_ddo = forms.ChoiceField(
        label = 'Demandado Notificado?',
        choices = [('no', 'NO'), ('si', 'SI')],
        help_text='Si el ddo no está notificado',
        initial = 'no',
        widget = forms.RadioSelect(
            attrs = {
                'class': 'form-control-sm'
            }
        )
    )
    # Si es Aud. de juicio P-F-C
    informe = forms.ChoiceField(
        label = 'Informes para Juicio',
        choices = [('no', 'NO'), ('si', 'SI')],
        help_text='Escoger "SI" pasa informes al SML, OPD o DAM',
        initial = 'no',
        widget = forms.RadioSelect(
            attrs = {
                'class': 'form-control-sm'
            }
        )
    )

    # indicaciones P-X-F-C
    ordenes = forms.ChoiceField(
        label='Decrete orden?',
        choices=[('no aplica', 'No Aplica'),('arresto', 'Arresto'), ('recogimiento', 'Recogimiento')],
        initial='no aplica',
        widget=forms.RadioSelect(
            attrs={
                'class': 'form-control-sm'
            }
        )
    )

    juez = forms.ModelChoiceField(
        label = 'Juez Radicada',
        queryset= User.objects.filter(is_active=True, unidad=8),
        empty_label='Seleccione Juez',
        widget=forms.Select(
            attrs={
                'class': 'form-control form-control-sm'
            }
        )
    )

    ct = forms.ModelChoiceField(
        label='C. T. Radicada',
        queryset=User.objects.filter(is_active=True, unidad=7),
        empty_label='Seleccione C. T.',
        widget=forms.Select(
            attrs={
                'class': 'form-control form-control-sm'
            }
        )
    )


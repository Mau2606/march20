from django import forms
from core.admisibilidad.models import Admisibilidad


class AdmisibilidadJuezForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(AdmisibilidadJuezForm, self).__init__(*args, **kwargs)

    class Meta:
        model = Admisibilidad
        exclude = ['rit', 'juez', 'notas_publico', 'forma_ingreso', 'evaluacion_puig', 'ct', 'sugerencias', 'prioridad',
                   'proveido', 'proveedor', 'estado_adm', 'estado_user', 'date_add', 'date_upd', 'history']
        widgets = {
            'indicaciones_juez': forms.Textarea(
                attrs={
                    'placeholder': 'Anotar instrucciones para proveedor',
                    'class': 'form-control form-control-sm p-3',
                    'rows': '8',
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
                a.estado_adm = 5
                a.estado_user = usuario
                a.save()
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data

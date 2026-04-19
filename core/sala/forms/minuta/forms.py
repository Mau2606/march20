from django import forms
from django.forms import ModelForm, Form

from core.sala.models.minuta.models import Minuta



class MinutaFiltroEstado(Form):
    filtroEstado = forms.ChoiceField(
        choices=[(1,'Vigente'),(2, 'Archivada')],
        initial=1,
        label='Estado',
        widget= forms.Select(
            attrs = {
                'class': 'form-control form-control-sm',
            }
        )



    )

class MinutaForm(ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    class Meta:
        model = Minuta
        exclude = ['user_add', 'creado_el', 'fecha_estado', 'estado']
        #         fields = 'username', 'first_name', 'last_name', 'email', 'unidad', 'cargo',  'groups','image', 'is_active'
        widgets = {
            'rit': forms.TextInput(
                attrs={
                    'placeholder': 'EJ: C-9999-2020',
                    'maxLength': '12',
                    'class': 'form-control text-uppercase',
                    'style': 'width:35%',
                    'autocomplete': 'off',
                    'pattern': '[ACEFIMPRSTVWXZacefimprstvwxz]-([1-9]{1})([0-9]{0,4})-(20[0-2][0-9])',
                    'title' : "el RIT no tiene un formato válido"
                },
            ),
            'parte': forms.Select(
                attrs={
                    'class': 'form-control',
                    'style': 'width:35%',
                }
            ),
            'observacion': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'style': 'width:35%',
                    'autocomplete': 'off',
                }
            ),
            'minuta': forms.FileInput(

                attrs={
                    'class': 'form-control-file',
                    'style': 'width:35%',
                    'required': True

                }
            ),

        }

    # def clean(self):
    #     # 2.5MB - 2621440
    #     # 5MB - 5242880
    #     # 10MB - 10485760
    #     # 20MB - 20971520
    #     # 50MB - 5242880
    #     # 100MB 104857600
    #     # 250MB - 214958080
    #     # 500MB - 429916160
    #     MAX_UPLOAD_SIZE = 5242880
    #     cleaned = super().clean()
    #     if len(cleaned['minuta']) <= 50:
    #         raise forms.ValidationError('El archivo excede su tamaño.')
    #
    #     return cleaned

    def save(self, usuario, commit=True):
        data = {}
        form = super()
        try:
            if form.is_valid():
                print("valid")
                m = form.save(commit=False)
                m.user_add = usuario
                m.save()
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data

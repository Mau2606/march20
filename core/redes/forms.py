from django import forms
from django.forms import ModelChoiceField, Select

from core.redes.models import Institucion, Region, Provincia, Comuna, Profesional
from core.apiTribunal.validations.validators import _format_rut_bd


class InstitucionForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
       super().__init__(*args, **kwargs)


    #     for form in self.visible_fields():
    #         form.field.widget.attrs['class'] = 'form-control'
    #         form.field.widget.attrs['autocomplete'] = 'off'
    #     # self.fields['username'].widget.attrs['autofocus'] = True
    # self.fields['provincia'].required = False;

    region = ModelChoiceField(
        queryset=Region.objects.all(),
        empty_label='Seleccione una Región',
        widget=Select(attrs={
            'class': 'form-control select2',
            'style': 'width:100%',
            'id': 'region',
            'required': 'false'

        }))

    # sel_comuna = ModelChoiceField(
    #     queryset=Comuna.objects.none(),
    #     empty_label='Seleccione una Comuna',
    #     widget=Select(attrs={
    #         'class': 'form-control select2',
    #         'style': 'width:100%',
    #         'id': 'sel_comuna'
    #     }))

    # provincia = ModelChoiceField(
    #     queryset=Provincia.objects.none(),
    #     empty_label='Seleccione una Región',
    #     widget=Select(attrs={
    #         'class': 'form-control select2',
    #         'style': 'width:100%',
    #     }
    #     ))

    class Meta:
        model = Institucion
        exclude = ['history']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'form-control text-uppercase',
                    'autocomplete': 'off',
                    'placeholder': 'Nombre de Institución',
                    'required': 'true'
                }
            ),
            'rut_sitfa': forms.TextInput(
                attrs={
                    'class': 'form-control text-uppercase val_run',
                    'autocomplete': 'off',
                    'placeholder': 'EJ: 550-9'
                }
            ),
            # 'region': forms.Select(
            #     attrs={
            #         'class': 'form-control select2',
            #         'style': 'width:100%',
            #         'required': 'true'
            #     }
            # ),
            # 'provincia': forms.Select(
            #     attrs={
            #         'class': 'form-control select2',
            #         'style': 'width:100%',
            #         'required': 'false'
            #     }
            # ),

            'comuna': forms.Select(
                choices=Comuna.objects.none(),
                attrs={
                    'class': 'form-control select2',
                    'style': 'width:100%',
                    'required': 'true'
                }
            ),
            'direccion': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'autocomplete': 'off',
                    'placeholder': 'EJ: Alvarez de Toledo 1020',
                    'required': 'true'
                }
            ),
            'territorio': forms.SelectMultiple(
                attrs={
                    'class': 'form-control select2',
                    'style': 'width:100%',
                    'autocomplete': 'off',
                    'required': 'true'
                }
            ),
            'emails': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'autocomplete': 'off',
                    'multiple': True,
                    'placeholder': 'EJ: correo1@inst.cl, correo2@inst.com',
                    'required': 'true'

                }
            ),
            'fono': forms.HiddenInput(
                attrs={
                    'class': 'form-control',
                    'autocomplete': 'off',
                }
            )
        }

    def save(self, usuario, commit=True):
        data = {}
        form = super()
        try:
            if form.is_valid():
                m = form.save(commit=False)
                m.user = usuario
                m.save()
                m.territorio.clear()
                for c in self.cleaned_data['territorio']:
                    m.territorio.add(c)
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data


class ProfesionalForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(ProfesionalForm, self).__init__(*args, **kwargs)
        self.fields['institucionId'].choices = [('','Seleccione Institución')] + [(i.id, i.nombre) for i in Institucion.objects.filter(estado=1).order_by('nombre')]

    class Meta:
        model = Profesional
        exclude = ['history', 'user']
        widgets = {

            'run_pro': forms.TextInput(
                attrs={
                    'class': 'form-control text-uppercase',
                    'autocomplete': 'off',
                    'placeholder': 'EJ: 550-9'
                }
            ),
            'nombres': forms.TextInput(
                attrs={
                    'class': 'form-control text-uppercase',
                    'autocomplete': 'off',
                    'placeholder': 'Nombres',
                    'required': 'true'
                }
            ),
            'apellidos': forms.TextInput(
                attrs={
                    'class': 'form-control text-uppercase',
                    'autocomplete': 'off',
                    'placeholder': 'Apellidos',
                    'required': 'true'
                }
            ),
            'institucionId': forms.Select(
                attrs={
                    'class': 'form-control select2',
                    # 'style': 'width:100%',
                    'required': 'true'
                }
            ),
            'cargo': forms.Select(
                attrs={
                    'class': 'form-control',
                    #'style': 'width:100%',
                    'required': 'true'
                }
            ),
            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control text-lowercase',
                    'autocomplete': 'off',
                    'placeholder': 'EJ: correo1@inst.cl',
                    'required': 'true'

                }
            ),
            'fono': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'autocomplete': 'off',
                    'placeholder': 'EJ: 934567891 ó 232221071',
                    #'required': 'false',
                    'pattern': "[2,9]{1}[2-9]{1}[0-9]{7}",
                    'maxLength': '9',
                }
            ),


        }

    def clean_fono(self):
        data = self.cleaned_data.get('fono')
        print(self.cleaned_data.get('fono'))
        return f"+569{str(data)}" if data != None else ''


    def clean_run_pro(self):
        data = self.cleaned_data.get('run_pro')
        return _format_rut_bd(data)

    def save(self, usuario, commit=True):
        data = {}
        form = super()
        try:

            if form.is_valid():
                p = form.save(commit=False)
                p.user = usuario
                p.save()
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data

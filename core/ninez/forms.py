import datetime

from django import forms

# from core.apiTribunal.converters.date import DateConvert
from django.forms import DateField

from config import settings
from core.apiTribunal.forms.rit import RitWidget
from core.ninez.models import Derivacion


class DerivacionForm(forms.ModelForm):
    fecha_documento = DateField( initial=datetime.date.today())

    class Meta:
        model = Derivacion
        # fields = 'rit', 'tipo_plazo', 'otro_plazo', 'rango_fechas'  # , 'fecha_ingreso', 'fecha_revision'
        exclude = ['user_ct', 'fecha_creacion', 'fecha_actualizacion']
        widgets = {

            'rit': RitWidget(),

            'tipo_documento': forms.RadioSelect(
                attrs={
                    'class': 'form-check-input',
                },

            ),
            'fecha_documento': forms.DateInput(

                attrs={
                    'class': 'form-control form-control-sm',
                },
            ),
            'nna': forms.TextInput(
                attrs={
                    'class': 'form-control form-control-sm text-uppercase',
                    'placeholder': 'Nombre de pila del NNA (Sólo referencial)',
                    'autocomplete': 'off'
                },

            ),
            'linea_accion': forms.Select(

                attrs={
                    'class': 'form-control form-control-sm',
                },

            ),
            'tipo_programa': forms.Select(

                attrs={
                    'class': 'form-control form-control-sm',
                    'disabled': True

                },

            ),
            'sugerencia': forms.TextInput(

                attrs={
                    'class': 'form-control form-control-sm',
                    'placeholder': 'Nombre del programa',
                    'autocomplete': 'off'
                },

            ),
            'complejidad': forms.Select(

                attrs={
                    'class': 'form-control form-control-sm',
                },

            ),
            'plazo_intervencion': forms.NumberInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': '1 a 24',
                    'autocomplete': 'off',
                    'min': 1,
                    'max': 24
                },
            ),
            'plazo_informe': forms.NumberInput(

                attrs={
                    'class': 'form-control',
                    'placeholder': '1 a 6',
                    'autocomplete': 'off',
                    'min': 1,
                    'max': 6
                },
            ),
            'articulo_80bis': forms.CheckboxInput(
                attrs={
                    'data-toggle': 'toggle',
                    'data-style': 'slow',
                    'data-size' : 'sm',
                    'data-width': '100',
                    'data-on': 'SI',
                    'data-off': 'NO',
                    'data-onstyle': 'success',
                    'data-offstyle': 'dark',
                }
            ),
            'objetivos_medida': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Indicaciones especificas de la medida',
                    'autocomplete': 'off',
                    'rows': 3,
                    'maxLength': '1000'
                },
            ),

            'causales': forms.CheckboxSelectMultiple(
                attrs={
                    'class': 'custom-control-input',
                },
            ),
            'derechos_vulnerados': forms.CheckboxSelectMultiple(
                attrs={
                    'class': 'custom-control-input',
                },
            ),
            'objetivos_generales': forms.CheckboxSelectMultiple(
                attrs={
                    'class': 'custom-control-input',
                },
            ),
            'condiciones_individuales': forms.CheckboxSelectMultiple(
                attrs={
                    'class': 'custom-control-input',
                },
            ),

            # 'otro_plazo': forms.TextInput(
            #     attrs={
            #         'placeholder': 'Escriba su plazo',
            #         'maxLength': '100',
            #         'class': 'form-control form-control-border border-width-2',
            #         'style': 'width:100%',
            #         'autocomplete': 'off'
            #     },
            # ),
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
            # 'fecha_revision': forms.TextInput(
            #     attrs={
            #         'placeholder': 'DD/MM/AAAA',
            #         'class': 'form-control form-control-border border-width-2 datetimepicker-input',
            #         'data-target': "#dtp_revision",
            #         'data-toggle': "datetimepicker",
            #         'style': 'width:100%',
            #         'autocomplete': 'off'
            #     },
            # ),

        }

    # def clean_causales(self):
    #     data = self.cleaned_data['causales']
    #     print("pasa por acá")
    #     if len(data) == 0:
    #         self.add_error(self,"debe seleccionar al menos una Causal de Derivación")
    #     return data

    def save(self, usuario, commit=True):
        data = {}
        form = super()

        try:
            if form.is_valid():
                print("valid")
                d = form.save(commit=False)
                d.user_ct = usuario
                d.save()
                d.causales.clear()
                d.derechos_vulnerados.clear()
                d.objetivos_generales.clear()
                d.condiciones_individuales.clear()
                for c in self.cleaned_data['causales']:
                    d.causales.add(c)
                for dv in self.cleaned_data['derechos_vulnerados']:
                    d.derechos_vulnerados.add(dv)
                for o in self.cleaned_data['objetivos_generales']:
                    d.objetivos_generales.add(o)
                if len(self.cleaned_data['condiciones_individuales'])>0:
                    for c in self.cleaned_data['condiciones_individuales']:
                        d.condiciones_individuales.add(c)
            else:
                data['error'] = "Formulario incompleto. Favor revisar"
        except Exception as e:
            data['error'] = str(e)
        return data

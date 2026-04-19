import datetime
from django import forms
from datetime import date
from django.forms import fields, widgets
from core.apiTribunal.validations.validators import generarte_year, letras_rit
from core.apiTribunal.choices.choices_fechas import MONTHS




# RIT
class RitWidget(forms.MultiWidget):

    def __init__(self,attrs=None, tipo=1):
        widgets = (
            forms.Select(
                attrs={
                    'class': 'form-control',
                    'style': 'width:60px !important;'
                },
                choices=letras_rit(tipo)
            ),
            forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': '99999',
                    'autocomplete': 'off',
                    'pattern': '\d*',
                    'maxLength': '5',
                    # 'oninvalid':"this.setCustomValidity('Ingrese Número de RIT válido, entre 1 y 99999')",
                    # 'onvalid': "this.setCustomValidity('')",
                    'title': 'Ingrese sólo números',
                    'style': 'width:70px !important;'
                }
            ),

            forms.Select(
                attrs={
                    'class': 'form-control',
                    'style': 'width:80px !important;'
                },
                choices=generarte_year()
            )
        )
        super(RitWidget, self).__init__(widgets, attrs)

    def decompress(self, value):
        if isinstance(value, str):
            letter, number, year = value.split("-")
            return [letter, number, year]
        return [None, None, None]

    def value_from_datadict(self, data, files, name):
        letter, number, year = super().value_from_datadict(data, files, name)
        return '{}-{}-{}'.format(letter, number, year)

    def subwidgets(self, name, value, attrs=None):
        context = self.get_context(name, value, attrs)
        return context['widget']['subwidgets']

    def format_output(self, rendered_widgets):
        return rendered_widgets[0]+'-'+rendered_widgets[1]+'-'+rendered_widgets[2]

class RitField(forms.MultiValueField):
    widget = RitWidget

    def __init__(self, *args, **kwargs):
        fields=(forms.CharField(), forms.CharField(), forms.CharField())
        super(RitField, self).__init__(fields, *args, **kwargs)

    def compress(self, data_list):
        if data_list[0] in fields.EMPTY_VALUES or data_list[1] in fields.EMPTY_VALUES or data_list[2] in fields.EMPTY_VALUES:
            raise fields.ValidateError('RIT no válido')
        if data_list:
            return data_list[0]+"-"+str(data_list[1])+"-"+str(data_list[2])

# fecha seleccion

class DateSelectorWidget(forms.MultiWidget):
    def __init__(self, attrs=None):
        date = datetime.date.today()
        days = [(1, 1) ]
        months = [(k,v) for k,v in MONTHS.items()]
        years = [(year, year) for year in range(2021, int(date.strftime("%Y"))+2)]
        widgets = [
            forms.Select(

                attrs={
                    'class': 'form-control',
                    'style': 'display:none'
                },
                choices=days,
            ),
            forms.Select(
                attrs={
                    'class': 'form-control',
                    'style': 'min-width:70px !important; margin: 0px 5px !important;'
                },
                choices=months
            ),
            forms.Select(
                attrs={
                    'class': 'form-control pl-4',
                    'style': 'min-width:70px !important; margin: 0px 5px !important;'
                },
                choices=years
            ),
        ]
        super().__init__(widgets, attrs)

    def decompress(self, value):
        if isinstance(value, date):
            return [value.day, value.month, value.year]
        elif isinstance(value, str):
            year, month, day = value.split('-')
            return [day, month, year]
        return [None, None, None]

    def value_from_datadict(self, data, files, name):
        day, month, year = super().value_from_datadict(data, files, name)
        # DateField expects a single string that it can parse into a date.
        return '{}-{}-{}'.format(year, month, day)


# if __name__ == "__main__":
#     letra = 'C'
#     numero = '123'
#     año = '2021'
#     lista =[letra, numero, año]
#     rit = letra+'-'+numero+'-'+año
#     rf = RitField()
#     comprimir = rf.compress(lista)
#
#     print(comprimir)

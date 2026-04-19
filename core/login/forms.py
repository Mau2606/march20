from django import forms
from django.contrib.auth.forms import AuthenticationForm
from core.apiTribunal.validations.validators import _format_rut_bd

from core.user.models import User

class AuthenticationFormLogin(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super(AuthenticationFormLogin, self).__init__(*args, **kwargs)
        self.fields['inicio_en'].choices = [
        ('1', 'Gestión'),
        ('2', 'Home'),
    ]

    username = forms.CharField(widget=forms.TextInput(
        attrs={
            'placeholder': 'Ingrese su RUN',
            'class': 'form-control val_run',
            'autocomplete': 'off',
            'autofocus' : True
        }))
    inicio_en = forms.ChoiceField(
        initial=1,
        widget=forms.RadioSelect(
            attrs={
                'class': 'form-check-input',
            },

        )
    )

    def clean_username(self):
        username = _format_rut_bd(self.cleaned_data.get('username'))
        return username


class ResetPasswordForm(forms.Form):
    username = forms.CharField(widget=forms.TextInput(
        attrs={
            'placeholder': 'Ingrese su RUN',
            'class': 'form-control val_run',
            'autocomplete': 'off'
        }))

    def clean(self):
        cleaned = super().clean()
        if not User.objects.filter(username=cleaned['username']).exists():
            self._errors['error'] = self._errors.get('error', self.error_class())
            self._errors['error'].append('El usuario no existe')
            #raise forms.ValidationError('El usuario no existe')
        return cleaned

    def clean_username(self):
        username = _format_rut_bd(self.cleaned_data.get('username'))
        return username

    def get_user(self):
       username = self.cleaned_data.get('username')
       return User.objects.get(username=username)


class ChangePasswordForm(forms.Form):
    password = forms.CharField(widget=forms.PasswordInput(
        attrs={
            'placeholder': 'Ingrese una contraseña',
            'class': 'form-control',
            'autocomplete': 'off'
        }))

    confirmPassword = forms.CharField(widget=forms.PasswordInput(
        attrs={
            'placeholder': 'Repita la contraseña',
            'class': 'form-control',
            'autocomplete': 'off'
        }))

    def clean(self):
        cleaned = super().clean()
        password = cleaned['password']
        confirmPassword = cleaned['confirmPassword']

        if password != confirmPassword:
            self._errors['error'] = self._errors.get('error', self.error_class())
            self._errors['error'].append('Las contraseñas deben ser iguales no son iguales')
        elif len(password) < 6 or len(password) > 12:
            self._errors['error'] = self._errors.get('error', self.error_class())
            self._errors['error'].append('La contraseña debe tener entre 6 y 12 carácteres')
        return cleaned
from django import forms
from django.forms import ModelForm, Form

from core.user.models import User
from core.apiTribunal.validations.validators import _format_rut_bd


class UserForm(ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # for form in self.visible_fields():
        #     form.field.widget.attrs['class'] = 'form-control'
        #     form.field.widget.attrs['autocomplete'] = 'off'
        self.fields['first_name'].label = 'Nombres'
        self.fields['email'].label = 'E-mail'
        self.fields['username'].widget.attrs['autofocus'] = True

    class Meta:
        model = User
        # fields = 'username', 'first_name', 'last_name', 'email', 'unidad', 'cargo',  'groups','image', 'is_active', 'fecha_cumple', 'anexo'
        exclude = ['user_permissions', 'password', 'last_login', 'date_joined', 'is_superuser', 'is_staff']
        widgets = {
            'username': forms.TextInput(
                attrs={
                    'placeholder': 'Ingrese su RUN',
                    'maxLength': '12',
                    'class': 'form-control val_run',
                    'style': 'width:100%',
                    'autocomplete': 'off',
                },
            ),
            'first_name': forms.TextInput(

                attrs={
                    'placeholder': 'Ingrese nombres',
                    'maxLength': '100',
                    'class': 'form-control',
                    'style': 'width:100%',
                    'autocomplete': 'off'
                },
            ),
            'last_name': forms.TextInput(
                attrs={
                    'placeholder': 'Ingrese apellidos',
                    'maxLength': '100',
                    'class': 'form-control',
                    'style': 'width:100%',
                    'autocomplete': 'off'
                },
            ),
            'email': forms.EmailInput(
                attrs={
                    'placeholder': 'Ingrese su email',
                    'class': 'form-control',
                    'style': 'width:100%',
                    'autocomplete': 'off'
                },
            ),
            'unidad': forms.Select(
                attrs={
                    'class': 'form-control',
                    'style': 'width:100%',
                    'required': 'true'
                }
            ),
            'cargo': forms.Select(
                attrs={
                    'class': 'form-control',
                    'style': 'width:100%',
                    'required': 'true'
                }
            ),
            'groups': forms.SelectMultiple(
                attrs={
                    'class': 'form-control select2',
                    'style': 'width:100%',
                    'required': 'true'
                }
            ),
            'is_active': forms.CheckboxInput(
                attrs={
                    # 'class': 'form-control',
                    'data-toggle': 'toggle',
                    'data-style': 'slow',
                    'data-on': 'Activo'
                    , 'data-off': 'Inactivo',
                    'data-onstyle': 'success',
                    'data-offstyle': 'danger',
                    # 'style': 'width:100%',
                }
            ),
            'fecha_cumple': forms.DateInput(
                format='%d/%m/%Y',
                attrs={
                    'placeholder': 'DD-MM-AAAA',
                    'maxLength': '10',
                    'class': 'form-control',
                    'autocomplete': 'off',
                    # 'pattern': '(0[1-9]|[1-2][0-9]|3[0-1])-(0[1-9]|1[0-2])-((19|20)\d{2})$|^29-02-((19|20)(04|08|[2468][048]|[13579][26]))',
                    # 'oninvalid':"this.setCustomValidity('Formato de fecha no válido')",
                    # 'onvalid': "this.setCustomValidity('')",

                },
            ),
            'anexo': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    # 'maxLength': '4',
                    'min': '4000',
                    'max': "5000",
                    'autocomplete': 'off'
                },
            ),
        }

    def clean_username(self):
        data = _format_rut_bd(self.cleaned_data.get('username'))
        return data

    def save(self, commit=True):
        data = {}
        form = super()
        try:
            if form.is_valid():
                # print(self.cleaned_data['groups'])
                # pwd = self.cleaned_data['password']
                u = form.save(commit=False)
                u.username = _format_rut_bd(u.username)

                # if u.pk is None:
                #      u.set_password(pwd)
                # else:
                #     user = User.objects.get(pk=u.pk)
                #     if user.password != pwd:
                #         u.set_password(pwd)
                u.save()
                u.groups.clear()

                for g in self.cleaned_data['groups']:
                    # print(g)
                    u.groups.add(g)
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data


class UserProfileForm(ModelForm):
    class Meta:
        model = User
        fields = 'email', 'image', 'fecha_cumple', 'anexo'
        widgets = {
            'email': forms.EmailInput(
                attrs={
                    'placeholder': 'Ingrese su email',
                    'class': 'form-control',
                    #'style': 'width:100%',
                    'aria-describedby': "basic-addon1",
                    'autocomplete': 'off'
                },
            ),
            'fecha_cumple': forms.DateInput(
                format='%d/%m/%Y',
                attrs={
                    'placeholder': 'DD-MM-AAAA',
                    'maxLength': '10',
                    'class': 'form-control',
                    'autocomplete': 'off',
                    # 'pattern': '(0[1-9]|[1-2][0-9]|3[0-1])-(0[1-9]|1[0-2])-((19|20)\d{2})$|^29-02-((19|20)(04|08|[2468][048]|[13579][26]))',
                    # 'oninvalid':"this.setCustomValidity('Formato de fecha no válido')",
                    # 'onvalid': "this.setCustomValidity('')",

                },
            ),
            'anexo': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    # 'maxLength': '4',
                    'min': '4000',
                    'max': "5000",
                    'autocomplete': 'off'
                },
            ),
        }
        exclude = ['username', 'first_name', 'last_name', 'unidad', 'cargo', 'user_permissions', 'password',
                   'last_login', 'date_joined', 'is_superuser', 'is_active', 'is_staff', 'groups']

    def save(self, commit=True):
        data = {}
        form = super()
        try:
            if form.is_valid():
                form.save()
            else:
                data['error'] = form.errors
        except Exception as e:
            data['error'] = str(e)
        return data


class UserFilterEstado(Form):
    filtroEstado = forms.ChoiceField(
        choices=[(1, 'Activo'), (0, 'Inactivo')],
        initial=1,
        label='Estado',
        widget=forms.Select(
            attrs={
                'class': 'form-control form-control-sm',
            }
        )
    )

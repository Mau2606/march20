from django.contrib import admin
from django.contrib.admin import widgets

from core.apiTribunal.forms.rit import DateSelectorWidget
from core.homepage.models import IngresoMinimo, UTM
from django import forms


class IngresoMinimoAdminForm(forms.ModelForm):
    class Meta:
        fields = ('immr', 'desde', 'hasta')
        model = IngresoMinimo


    def clean(self):
        cleaned_data = super().clean()
        fecha_ini = cleaned_data.get('desde')
        fecha_fin = cleaned_data.get('hasta')

        if fecha_ini and fecha_fin:
            if fecha_ini >= fecha_fin:
                self.add_error('desde', 'Esta fecha debe ser menor a la fecha final')
                self.add_error('hasta', 'Esta fecha debe ser mayor a la fecha inicial')
                raise forms.ValidationError('La fecha de inicio no puede ser mayor a la fecha final')
        return cleaned_data

    # def save(self, commit=True):
    #     obj = super(IngresoMinimoAdminForm, self).save(commit=False)
    #
    #     if obj.usuario is None:
    #         obj.usuario = self.request.user
    #         print(obj.usuario)
    #
    #     if commit:
    #         obj.save()
    #     return obj


@admin.register(IngresoMinimo)
class IngresoMinimoAdmin(admin.ModelAdmin):
    form = IngresoMinimoAdminForm
    list_display = ('immr', 'periodo', 'date_created', 'usuario')
    readonly_fields = ('date_created', 'date_updated', 'usuario')
    fieldsets = (
        ('Ingreso Mínimo Remuneracional', {
            'fields': ('immr', 'desde', 'hasta')
        }),
        ('Estado', {
            'fields': ('date_created', 'date_updated', 'usuario'),
        }),
    )

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        form.base_fields["immr"].widget.attrs['style'] = "width:200px"
        form.base_fields["immr"].widget.attrs['placeholder'] = "EJ: 337000"
        return form

    def save_model(self, request, obj, form, change):
        obj.usuario = request.user
        obj.save()
        super(IngresoMinimoAdmin, self).save_model(request, obj, form, change)


class UTMAdminForm(forms.ModelForm):
    class Meta:
        model = UTM
        fields = ('utm', 'fecha')

        widgets = {
            'fecha' : DateSelectorWidget()
        }


@admin.register(UTM)
class UTMAdmin(admin.ModelAdmin):
    form = UTMAdminForm
    list_display = ('UTM', 'periodo', 'usuario', 'date_created')
    ordering = ('-id',)


    readonly_fields = ('usuario', 'date_created', 'date_updated', )

    def UTM(self, obj):
        UTM = '$ {:,.2f}'.format(obj.utm).replace(",", "@").replace(".", ",").replace("@", ".")
        return UTM

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        # form.base_fields["fecha"].widget =
        return form

    def save_model(self, request, obj, form, change):
        obj.usuario = request.user
        obj.save()
        super(UTMAdmin, self).save_model(request, obj, form, change)

# admin.site.register(IngresoMinimo, IngresoMinimoAdmin)

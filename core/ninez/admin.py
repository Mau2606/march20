from django.contrib import admin
from core.ninez.models import Derivacion, CausalDerivacion,ObjetivoGeneral,DerechoVulnerado,CondicionIndividual

# Register your models here.

@admin.register(Derivacion)
class FormularioDerivacionAdmin(admin.ModelAdmin):
    list_display = ('rit', 'nna', 'user_ct', 'fecha_creacion')


admin.site.register(CausalDerivacion)
admin.site.register(ObjetivoGeneral)
admin.site.register(DerechoVulnerado)
admin.site.register(CondicionIndividual)


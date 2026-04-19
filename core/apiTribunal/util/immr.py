import os, django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings") # project_name nombre del proyecto
django.setup()
from core.homepage.models import IngresoMinimo
from django.template.defaultfilters import date

class IMRM():

    def selIngreso(self):
        d_list=[]
        data = IngresoMinimo.objects.all().values_list('immr', 'desde', 'hasta')
        for d in data:

            per = date(d[1], 'F') + " de " + d[1].strftime('%Y') \
                    + " / " + date(d[2], 'F') + " de " + d[2].strftime('%Y')
            d_list.append({
                 'imrm': d[0], 'periodo': per,
            })

        print(d_list)




if __name__ == "__main__":
    obj = IMRM()
    obj.selIngreso()

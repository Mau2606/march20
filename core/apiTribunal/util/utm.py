import os, django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings") # project_name nombre del proyecto
django.setup()
from core.homepage.models import UTM
from datetime import date


class Utms():
    def __init__(self, a=date.today().year, m=date.today().month):
        self.año = a
        self.mes = m

    def formatear_numero(self, numero, decimal=0):
        formato = "{:,." + str(decimal) + "f}"
        return formato.format(numero).replace(",", "@").replace("@", ".")

    def utmtabla(self):
        # valor utm buscado en relación al año y mes
        try:
            utm_valor = UTM.objects.filter(fecha__year=self.año, fecha__month=self.mes).values('utm')[0]['utm']
        except Exception as e:
            utm_valor = UTM.objects.filter(fecha__year=self.año, fecha__month=self.mes-1).values('utm')[0]['utm']
        # procentaje para multiplicar
        nros = [i for i in range(1, 101)]
        # print(nros)
        column = dict()
        cont = 0
        lista = []
        for n in nros:
            if n % 10 != 0:
                lista.append(('{:.2f}'.format(n), self.formatear_numero(n * utm_valor)))
            else:
                lista.append(('{:.2f}'.format(n), self.formatear_numero(n * utm_valor)))
                column[cont] = lista
                cont += 1
                lista = []
        return column

    def UTM_dict(self):
        utms = UTM.objects.all()
        arr = []
        mes = [{1:'Enero', 2:'Febrero', 3:'Marzo', 4:'Abril', 5:'Mayo', 6:'Junio',
                7:'Julio', 8:'Agosto', 9:'Septiembre', 10:'Octubre', 11:'Noviembre', 12:' Diciembre'}]
        for obj in utms:
            arr.append({'year':obj.fecha.year, 'month': obj.fecha.month,
                        'month_str': mes[0][obj.fecha.month], 'utm': obj.utm})

        return arr


if __name__ == "__main__":
    pass
    #obj = IMRM()
    #obj.selIngreso()

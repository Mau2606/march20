import datetime
from datetime import date
import holidays

class Feriados:
    def __init__(self, formato='%d/%m/%Y'):
        self.fechas = []
        self.nombre_fechas = []
        self.formato = formato
        #self.feriados = holidays.CL(years=self.list_year())
        self.feriados = holidays.country_holidays('CL',years=self.list_year())
        

    def obtener_fechas(self):
        for fecha, nombre  in self.feriados.items():
            self.fechas.append(self.formatear_fechas(fecha))
            self.nombre_fechas.append(nombre)

        return {'fechas': self.reverse_list(self.fechas), 'nombre': self.reverse_list(self.nombre_fechas)}

    def reverse_list(self, lista):
        inverso=[]
        orden_inverso = reversed(lista)
        for f in orden_inverso:
            inverso.append(f)
        return inverso

    def list_year(self):
        hoy= date.today()
        year_inicio = int(hoy.strftime("%Y")) - 1
        year_fin = year_inicio + 5
        years = [ y for y in range(year_inicio, year_fin)]
        return years

    def formatear_fechas(self, fecha):
       return date.strftime(fecha, self.formato)

    def isHoliday(self, fecha):
        return True if fecha in self.feriados else False



if __name__ == "__main__":
    feriados = Feriados()
    fecha = datetime.date.today()
    feriados.isHoliday(fecha)







import datetime

class Calcular():
    def __init__(self, indicador, valor, tipo_conversion):
        self.indicador = indicador
        self. valor = valor
        if tipo_conversion == 'UTM':
            self.tipo_conversion = 'UTM'
        elif tipo_conversion == 'IMRM':
            self.tipo_conversion = 'IMRM'

    def calculo(self):
        pass

    def porcentaje_a_dinero(self, porciento):
        return int (round(porciento * self.ingreso / 100))

    def dinero_a_porcentaje(self, dinero):
        return round(((dinero * 100) /self.ingreso),2)

class CalcularIMRM():
    def __init__(self, ingreso, utm):
        self.ingreso = ingreso
        self.utm = utm

    def dinero_a_utm(self, dinero):
        return round((dinero /self.utm),2)

    def formatear_dinero(self,dinero):
        return '$ % {:,.0f}'.format(dinero).replace(",", "@").replace("@", ".")

    def formatear_porcentaje(self,porciento):
        return '% % {:,.0f}'.format(porciento).replace(".", ",")

class CalcularUTM():
    def __init__(self, ingreso, utm):
        self.ingreso = ingreso
        self.utm = utm

class TablaIMRM(CalcularIMRM):
    def __init__(self, ingreso, utm):
        super().__init__(ingreso, utm)
        # self.rango = rango_porcentaje

    def calcularDinero(self, rango):
        # generamos el porcentaje entre el rango indicado
        porcentaje = [i for i in range(rango[0],rango[1])]
        # calculamos el dinero en relación al %
        imrm = [self.porcentaje_a_dinero(p) for p in porcentaje]
        return imrm

class Calculadora(CalcularIMRM):
    def __init__(self,ingreso, utm):
        super().__init__(ingreso, utm)

    def calcular(self, tipo_calculo, valor):
        return self.porcentaje_a_dinero(valor) if tipo_calculo == 1 else self.dinero_a_porcentaje(valor)


if __name__ == "__main__":
    imr_actual = 337000
    utm = {
        2021:{
            10: ['Octubre', 52842],
            11:['Noviembre', 53476],
            12: ['Diciembre', 54171]
        }
    }
    year, month = int(datetime.date.today().strftime('%Y')),int(datetime.date.today().strftime('%m'))

    for y in utm.keys():
        if year == y:
            for m in utm.values():
                if month in m.keys():
                    print(m[month])
    #exit()
    tabla = TablaIMRM(imr_actual, utm[-1])
    t500 = tabla.calcularDinero([1,501])


    for i in range(len(t500)):
         print(str(i+1) + ' % {:,.0f}'.format(t500[i]).replace(",", "@").replace("@", "."))
    calculadora = Calculadora(imr_actual, utm[-1])
    print(calculadora.formatear_porcentaje(calculadora.calcular(1,35)))
    print(str(calculadora.calcular(2, 100000)) + " - " + str(calculadora.dinero_a_utm(100000)))
    print(calculadora.calcular(2, 130000))
    print(calculadora.calcular(2, 90000))
    print(calculadora.calcular(2, 212500))
    print(calculadora.calcular(2, 33700))
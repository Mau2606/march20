from datetime import datetime, date, time, timedelta


class DateConvert:
    def __init__(self, fecha):
        self.fecha = fecha

    # fecha para mostrar
    def date_string_iso(self, format='%d/%m/%Y'):
        return datetime.strptime(self.fecha, format).strftime('%Y-%m-%d')

    def date_string_display(self, format='%d/%m/%Y'):
        return date.strftime(self.fecha, format)

    def date_string_certificate(self):
        meses = {'01': 'Enero', '02': 'Febrero', '03': 'Marzo', '04': 'Abril', '05': 'Mayo', '06': 'Junio',
                 '07': 'Julio', '08': 'Agosto', '09': 'Septiembre', '10': 'Octubre', '11': 'Noviembre',
                 '12': 'diciembre'}
        fecha = self.date_string_display().split('/')
        certificacion = f"{fecha[0]} de {meses[fecha[1]]} de {fecha[2]}"

        return certificacion

    def date_object(self, formato='%d/%m/%Y'):
        return datetime.strptime(self.fecha, formato)

    def time_string_display(self):
        return time.strftime(self.fecha, '%H:%M')


class CalcularFechas:
    def __init__(self):
        self.hoy = date.today()

    def verifica_formato(self, fecha):
        ok = True
        print(ok)
        try:
            print("try antes", ok)
            DateConvert(DateConvert(fecha).date_string_display()).date_string_iso()
            print("try despues", ok)
        except Exception as e:
            print(e)
            ok = False
            print("except", ok)
        finally:
            print("finally", ok)
            return ok


    def diferencia_fechas(self, fecha1, fecha2=date.today()):
        diferencia = fecha1 - fecha2
        return "-" + str(abs(diferencia.days))


class Bloques:
    def __init__(self):
        self.bloques = {}

    def formateoDeBloques(self):
        fecha = datetime.now()
        y = int(fecha.strftime('%Y'))
        m = int(fecha.strftime('%m'))
        d = int(fecha.strftime('%d'))

        hora_inicial = datetime(y, m, d, hour=8, minute=00, second=00)
        td = timedelta(minutes=15)

        for i in range(1, 29):
            hora = hora_inicial.strftime('%H:%M')
            hora_siguiente = hora_inicial + td
            hora_s = hora_siguiente.strftime('%H:%M')
            self.bloques[f'bloque{i}'] = (i, hora, hora_s)
            hora_inicial = hora_inicial + td
        return self.bloques

    def bloque_estado(self,horas_criterio, hora_ini, bloques):
        block_ocupados = self.lista_horas_criterio(horas_criterio)
        block_new = self.nuevo_bloque(hora_ini, bloques)
        for bn in block_new:
            for bo in block_ocupados:
                if bn == bo:
                    return False
        return True
    def nuevo_bloque(self, inicial,bloques):
        hoy = datetime.now()
        bloque_horas = []
        y, m, d, h = int(hoy.strftime('%Y')), int(hoy.strftime('%m')), int(hoy.strftime('%d')), inicial.split(":")
        fecha = datetime(y, m, d, hour=int(h[0]), minute=int(h[1]), second=00)
        for i in range(0, int(bloques)):
            minutos = 15 * i
            hora_bloque = (fecha + (timedelta(minutes=minutos))).strftime('%H:%M')
            bloque_horas.append(hora_bloque)
        return bloque_horas


    def lista_horas_criterio(self,horas):
        hoy = datetime.now()
        ocupadas = []

        for hora in horas:
            bloques = hora['nro_bloques']
            hora = hora['hora_inicio'].strftime('%H:%M')
            y, m, d, h = int(hoy.strftime('%Y')), int(hoy.strftime('%m')), int(hoy.strftime('%d')), hora.split(":")
            fecha = datetime(y, m, d, hour=int(h[0]), minute=int(h[1]), second=00)

            for i in range(0,bloques):
                 minutos = 15 * i
                 hora_bloque = (fecha + (timedelta(minutes=minutos))).strftime('%H:%M')
                 ocupadas.append(hora_bloque)
        return ocupadas


    def blockSelectFormat(self):
        block = self.formateoDeBloques()
        select = [];
        for v in block.values():
            select.append((v[1], v[1]))
        return select


if __name__ == "__main__":
    # fecha_string = '17/11/2021'
    # obj = Bloques().blockSelectFormat()
    horas = [{'hora_inicio': datetime.time(8, 0), 'nro_bloques': 4},
             {'hora_inicio': datetime.time(9, 0), 'nro_bloques': 3},
             {'hora_inicio': datetime.time(9, 45), 'nro_bloques': 3},
             {'hora_inicio': datetime.time(10, 30), 'nro_bloques': 3},
             {'hora_inicio': datetime.time(11, 15), 'nro_bloques': 3},
             {'hora_inicio': datetime.time(12, 0), 'nro_bloques': 4},
             {'hora_inicio': datetime.time(13, 0), 'nro_bloques': 4},
             {'hora_inicio': datetime.time(14, 0), 'nro_bloques': 4}]
    hora = '09:15'
    block = 3
    obj = Bloques()
    obj.lista_horas(horas)

    # fecha_object = DateConvert(fecha_string).date_object()

    # dif = CalcularFechas().diferencia_fechas(fecha_object)

    # hoy = date.today()
    # print(hoy)
    # fecha = DateConvert(hoy).date_string_display('%d-%m-%Y')
    # print(fecha)

    # hoy = date.today()
    # print(hoy)
    # cert = DateConvert(hoy).date_string_certificate()
    # print(cert)

    # obj = DateConvert(fecha_string)
    # print(obj.reverse_date())
    # objetofecha = datetime.strptime(fecha_string, '%d/%m/%Y')
    # print(objetofecha)
    #
    # obj2 = CalcularFechas().verificar_fecha_plazo(objetofecha)
    # print(obj2)



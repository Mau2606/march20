import datetime
from django.conf import settings
import json
import django
import os

#os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
#django.setup()
from core.apiTribunal.converters.date import DateConvert, CalcularFechas
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from django.template.loader import render_to_string

from config import settings
# from core.sala.models.lectura.models import LecturaFallo
from core.plazo.models import Plazo
from core.user.models import User
from core.apiTribunal.util.feriados import Feriados


class NotificationsSend():

    def __init__(self):
        self.URL = settings.DOMAIN if not settings.DEBUG else '127.0.0.1:8000'
        self.hoy = datetime.date.today()
        self.hoy_cert = DateConvert(self.hoy).date_string_certificate()

    # def getLecturas(self):
    #     data, list_lec_hoy, list_lec_pen = {}, [], []
    #     email = ''
    #
    #     # Lecturas del día
    #     lecturas_hoy = LecturaFallo.objects.filter(estado_lectura__lte=2, lectura_programada=self.hoy)
    #     if len(lecturas_hoy) > 0:
    #         # obtenemos a todos los usuarios activos pertenecientes a la Unidad de Sala
    #         users = User.objects.filter(unidad=2, is_active=True).values('email')
    #         cont = 1
    #         # concatenamos los e-mail
    #         for user in users:
    #             email += user['email'] + (',' if cont < len(users) else '')
    #             cont += 1
    #         data['emails'] = email
    #
    #         for lectura in lecturas_hoy:
    #             list_lec_hoy.append({
    #                 'rit': lectura.rit_lectura,
    #                 'hora': DateConvert(lectura.hora_programada).time_string_display(),
    #                 'sala': lectura.sala_programada,
    #                 'juez': lectura.user_juez.shortName(),
    #                 'estado': lectura._estadoLectura(lectura.estado_lectura)['estado']})
    #
    #         data['lecturas_hoy'] = list_lec_hoy
    #
    #         # Lecturas Atrasadas
    #         lecturas_atrasadas = LecturaFallo.objects.filter(estado_lectura__lte=2, lectura_programada__lt=self.hoy)
    #         #
    #         data['lecturas_pendientes'] = []
    #         if len(lecturas_atrasadas) > 0:
    #             for lectura in lecturas_atrasadas:
    #                 list_lec_pen.append({
    #                     'rit': lectura.rit_lectura,
    #                     'fecha': DateConvert(lectura.lectura_programada).date_string_display(),
    #                     'hora': lectura.hora_programada,
    #                     'sala': lectura.sala_programada,
    #                     'juez': lectura.user_juez.shortName(),
    #                     'retraso': CalcularFechas().diferencia_fechas(lectura.lectura_programada)
    #                 })
    #             data['lecturas_pendientes'] = list_lec_pen
    #             self.prepareEmailLecturas(data)
    #
    #     else:
    #         print("no existen lecturas pendientes")
    #
    #
    # def prepareEmailLecturas(self, datos):
    #     content = render_to_string('lecturafallo/send_email_lecturas.html', {
    #         'hoy': self.hoy_cert,
    #         'lecturas_hoy': datos['lecturas_hoy'],
    #         'lecturas_atrasadas': datos['lecturas_pendientes'],
    #         'link_login': 'http://{}/login/'.format(self.URL),
    #     })
    #     subject = 'Lectura de Fallo'
    #     self.sendEmail(datos['emails'], subject, content)

    def getPlazosUser(self):
        plazos_user, data, users = {}, {}, set()
        plazos = Plazo.objects.filter(estado=1, fecha_revision__lte=self.hoy)

        if len(plazos) > 0:
            self.getPlazosAdmin(plazos)

            for p in plazos:
                users.add((p.ingresado_por.shortName(),p.ingresado_por.email, p.ingresado_por.get_full_name()))

            for u in users:
                data[u[0]] = {'email':u[1], 'nombre': u[2]}
                plazosUser = []
                for plazo in plazos:
                    if u[0] == plazo.ingresado_por.shortName():
                        plazosUser.append({'rit':plazo.rit,
                                           'plazo': plazo.get_estado(),
                                           'revision':DateConvert(plazo.fecha_revision).date_string_display(),
                                           'estado': plazo.get_estado_display(),
                                           'retraso': CalcularFechas().diferencia_fechas(plazo.fecha_revision)
                                           })
                data[u[0]].update({'plazos': plazosUser})

            self.prepareEmailPlazosUser(data)
        else:
            print('No existen plazos para notificar')

    def prepareEmailPlazosUser(self, datos):
        for d in datos.items():
            content = render_to_string('plazo/send_email_plazos_user.html', {
                'hoy': self.hoy_cert,
                 'nombre': d[1]['nombre'],
                'plazos': d[1]['plazos'],
                'link_login': 'http://{}/login/'.format(self.URL),
            })
            subject = f"Plazos hoy {DateConvert(self.hoy).date_string_display('%d-%m-%Y')}"
            self.sendEmail(d[1]['email'], subject, content)

    def getPlazosAdmin(self, plazos):
        data, pendientes, emails, cont = {}, [], '', 1
        users = User.objects.filter(is_active=True, is_staff=True).values_list('email')
        for email in users:
            emails += email[0]  + (',' if cont < len(users) else '')
            cont+=1
        data['emails'] = emails

        for plazo in plazos:
            pendientes.append({'rit': plazo.rit,
                               'plazo': plazo.get_estado(),
                               'revision':DateConvert(plazo.fecha_revision).date_string_display(),
                               'estado': plazo.get_estado_display(),
                               'retraso': CalcularFechas().diferencia_fechas(plazo.fecha_revision),
                               'funcionario':plazo.ingresado_por.shortName(),
                               'unidad': plazo.ingresado_por.get_unidad_display(),
                               'estado_user': 'activo' if plazo.ingresado_por.is_active else 'inactivo',
                               })
        data['plazos'] = pendientes
        self.prepareEmailPlazosAdmin(data)

    def prepareEmailPlazosAdmin(self, datos):
        content = render_to_string('plazo/send_email_plazos_admin.html', {
            'hoy': self.hoy_cert,
            'plazos': datos['plazos'],
            'link_login': 'http://{}/login/'.format(self.URL),
        })
        subject = 'Plazos pendientes'
        self.sendEmail(datos['emails'], subject, content)

    def sendEmail(self, email, subject, content ):
        try:
            mailServer = smtplib.SMTP(settings.EMAIL_HOST, settings.EMAIL_PORT)
            mailServer.starttls()
            mailServer.login(settings.EMAIL_HOST_USER, settings.EMAIL_HOST_PASSWORD)
            email_to = [email]

            mensaje = MIMEMultipart('alternative')
            mensaje['From'] = settings.EMAIL_HOST_USER
            mensaje['To'] = ", ".join(email_to)
            mensaje['Subject'] = f"MARCH - {subject}"
            mensaje.add_header('Content-Type', 'text/html')

            mensaje.attach(MIMEText(content, 'html'))
            mailServer.sendmail(settings.EMAIL_HOST_USER, email_to, mensaje.as_string())
            print("correo enviado correctamente")

        except Exception as e:
            pass

        finally:
            pass

def email_plazos_test():
    try:
        mailServer = smtplib.SMTP(settings.EMAIL_HOST, settings.EMAIL_PORT)
        mailServer.starttls()
        mailServer.login(settings.EMAIL_HOST_USER, settings.EMAIL_HOST_PASSWORD)
        email_to = ['mau2606@gmail.com']
        subject = 'prueba'
        mensaje = MIMEMultipart('alternative')
        mensaje['From'] = settings.EMAIL_HOST_USER
        mensaje['To'] = ", ".join(email_to)
        mensaje['Subject'] = f"MARCH - {subject}"
        mensaje.add_header('Content-Type', 'text/html')

        mensaje.attach(MIMEText("<h1>prueba</h1>", 'html'))
        mailServer.sendmail(settings.EMAIL_HOST_USER, email_to, mensaje.as_string())
        print("correo enviado correctamente")
    except Exception as e:
        print('excepción')
        print(str(e))
    finally:
        print('terminado')
    return "done"

if __name__ == "__main__":
    notify = NotificationsSend()
    feriados = Feriados()
    email_plazos_test()
    # dieciocho = datetime.datetime(2022, 9, 18)
    # print(feriados.isHoliday(dieciocho))

    #if not feriados.isHoliday(notify.hoy):
        #notify.getLecturas()
        #notify.getPlazosUser()

    # hoy_dia = datetime.date.today()
    # plazos = Plazo.objects.filter(estado=1, fecha_revision__lte=hoy_dia)
    # print(plazos)

    #notify = NotificationsSend()
    #notify.getPlazosUser()

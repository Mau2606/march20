import os
import smtplib
import json
import django
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from celery import shared_task
import datetime

from django.template.loader import render_to_string

from config import settings
from core.apiTribunal.converters.date import DateConvert, CalcularFechas
from core.apiTribunal.util.feriados import Feriados
from core.plazo.models import Plazo

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

URL = settings.DOMAIN if not settings.DEBUG else '127.0.0.1:8000'
hoy = datetime.date.today()
hoy_cert = DateConvert(hoy).date_string_certificate()

# @shared_task(bind=True)
# def fun(self):
#     # operations
#     print("You are in Fun function")
#     return "done"

@shared_task(bind=True)
def email_plazos(self):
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
    # feriados = Feriados()
    # print("en email_plazos")
    # if not feriados.isHoliday(hoy):
    #     return " No es feriado"
    # return "Es feriado"
    #plazos = Plazo.objects.filter(estado=1, fecha_revision__lte=hoy)
    #getPlazosUser()
    #print('email plazos test')
    return "done"



def test_plazos(arr):
    print(arr)


def getPlazosUser():

    plazos_user, data, users = {}, {}, set()
    plazos = Plazo.objects.filter(estado=1, fecha_revision__lte=hoy)
    print(plazos)

    if len(plazos) > 0:
        # self.getPlazosAdmin(plazos)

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

        prepareEmailPlazosUser(data, URL)
    else:
        print('No existen plazos para notificar')

def prepareEmailPlazosUser(datos):
    for d in datos.items():
        content = render_to_string('plazo/send_email_plazos_user.html', {
            'hoy': hoy_cert,
             'nombre': d[1]['nombre'],
            'plazos': d[1]['plazos'],
            'link_login': 'http://{}/login/'.format(URL),
        })
        subject = f"Plazos hoy {DateConvert(hoy).date_string_display('%d-%m-%Y')}"
        sendEmail(d[1]['email'], subject, content)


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
    # feriados = Feriados()
    # print("en email_plazos")
    # if not feriados.isHoliday(hoy):
    #     return " No es feriado"
    # return "Es feriado"
    #plazos = Plazo.objects.filter(estado=1, fecha_revision__lte=hoy)
    #getPlazosUser()
    #print('email plazos test')
    return "done"

def sendEmail(email, subject, content ):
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

if __name__ == "__main__":
    email_plazos_test()
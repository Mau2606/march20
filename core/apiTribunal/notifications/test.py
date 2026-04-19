import datetime

import django
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()
from core.apiTribunal.converters.date import DateConvert, CalcularFechas
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from django.template.loader import render_to_string

from config import settings
from core.lecturafallo.models import LecturaFallo
from core.user.models import User

print("este es un test")

users = User.objects.all()

print(users)
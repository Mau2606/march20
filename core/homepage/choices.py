import datetime
import os,django
os.environ.setdefault ("DJANGO_SETTINGS_MODULE", "config.settings") # project_name nombre del proyecto
django.setup()

from core.homepage.models import UTM


def obtener_UTM():
    y = datetime.date.today().year
    m = datetime.date.today().month
    utm_mes = "SI" if UTM.objects.filter(fecha__year=2022, fecha__month=3).exists() else "NO"
    print(utm_mes)
    u = UTM()
    return u.fechas()



def utm_year(year_initial=2005, year_end=datetime.date.today().year):
    year= []
    ini_year=year_initial
    ini_now = year_end
    for y in range(ini_year, ini_now+1):
        year.append((str(y), str(y)))
    year.reverse()
    return year


if __name__=='__main__':
    y = utm_year()
    print(y)
    print(obtener_UTM())
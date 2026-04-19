import datetime

from django.core.exceptions import ValidationError
from rut_chile import rut_chile


def validate_rut(value):
    if rut_chile.is_valid_rut(value):
        return value
    else:
        raise ValidationError("El RUN no es válido")

def format_rut_label(value):
    return rut_chile.format_rut_with_dots(value)

def _format_rut_bd(value):
    return rut_chile.format_capitalized_rut_without_dots(value).replace("-","")


def generarte_year(year_initial=2005):
    year_rit= []
    date = datetime.date.today()
    ini_year=year_initial
    ini_now = date.year
    for y in range(ini_year, ini_now+1):
        year_rit.append((str(y), str(y)))
    year_rit.reverse()
    return year_rit


def letras_rit(tipo=1):
    # tipo 1 - Todos
    if tipo==1:
        return [('A','A'), ('C','C'),('E','E'),('F','F'),('I','I'),('M','M'),('P','P'),
                ('R','R'), ('S','S'),('T','T'),('V','V'),('W','W'),('X','X'),('Z','Z')]
    # tipo 2 - Admisibilidad
    if tipo==2:
        return [('F', 'F'), ('P', 'P'), ('I', 'I')]



if __name__ == "__main__":
    _format_rut_bd("15.483.436-2")
    print(generarte_year())



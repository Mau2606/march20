from django.utils.translation import gettext as _



def tiposAudiencias():
    opciones = [('preparatoria','Preparatoria'), ('juicio','Juicio'),('especial','Especial'),('revision','Revisión'),
              ('radicada','Radicada')]
    return opciones

def complejidadJuicio():
    opciones = [('facil','Fácil'), ('semi-complejo','Semi-Complejo'),('complejo','Complejo'),('no aplica','No aplica')]
    return opciones

def tiposClasificacion():
    opciones = [('CAJ','CAJ'), ('particular','Particular'),('no aplica','No aplica')]
    return opciones
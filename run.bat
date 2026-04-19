@echo off
echo Activando entorno virtual...
call .env-march\Scripts\activate.bat

echo Iniciando el servidor...
python manage.py runserver

pause

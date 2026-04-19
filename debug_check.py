import os
import sys
import django
from django.conf import settings
from django.core.management import call_command

# Add project root to path
sys.path.append(os.getcwd())
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

django.setup()

apps = [
    'core.user',
    'core.login',
    'core.homepage',
    'core.march',
    'core.redes',
    'core.sala',
    'core.plazo',
    'core.ninez',
    'core.oficio',
    'core.agenda',
    'core.admisibilidad'
]

print("--- Starting Per-App Check ---")
for app in apps:
    label = app.split('.')[-1]
    print(f"Checking {label}...")
    try:
        call_command('check', label)
        print(f"OK: {label}")
    except Exception as e:
        print(f"FAIL: {label} -> {e}")
    except SystemExit:
        print(f"FAIL: {label} -> SystemExit")

print("--- Finished ---")

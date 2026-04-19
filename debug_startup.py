import os
import sys
import traceback

# Add project root to path
sys.path.append(os.getcwd())

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

try:
    print("--- Starting Debug ---")
    import django
    print(f"Django version: {django.get_version()}")
    
    print("Calling django.setup()...")
    django.setup()
    print("Running system check...")
    from django.core.management import call_command
    try:
        call_command('check')
    except Exception as e:
        print(f"Check failed: {e}")
        import traceback
        traceback.print_exc()
    from django.core.management import call_command
    try:
        call_command('check')
    except SystemExit:
        print("System check failed (caught SystemExit).")
    except Exception:
        traceback.print_exc()
    print("System check finished.")
    
except Exception:
    print("!!! EXCEPTION CAUGHT !!!")
    traceback.print_exc()

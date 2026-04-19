import os
import sys
import traceback

sys.path.append(os.getcwd())
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

try:
    print("Setup Django...")
    import django
    django.setup()
    print("Django setup done.")
    
    print("Importing core.sala...")
    import core.sala
    print("Imported core.sala.")
    
    print("Importing core.sala.models...")
    import core.sala.models
    print("Imported core.sala.models.")
    
    print("Checking core.sala.models content:")
    print(dir(core.sala.models))

except Exception:
    traceback.print_exc()
except SystemExit:
    print("Caught SystemExit during import!")

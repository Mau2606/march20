from django.apps import AppConfig


class HomepageConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core.homepage'

    # def ready(self):
    #     from jobs import updater
    #     updater.start()


from django.apps import AppConfig
from .utils import load_logs



class ApiConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'api'

class LogsConfig(AppConfig):
    name = 'api'

    def ready(self):  #Django automatically calls ready() once the app is loaded
        load_logs()

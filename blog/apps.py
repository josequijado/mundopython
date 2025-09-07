from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _

class BlogConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "blog"
    verbose_name = _("Gestión del Blog")


    def ready(self):
        import blog.signals  # ← Importa tus señales aquí

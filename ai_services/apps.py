from django.apps import AppConfig


class AiServicesConfig(AppConfig):
    default_auto_field = "django_mongodb_backend.fields.ObjectIdAutoField"
    name = "ai_services"
    verbose_name = "AI Services"

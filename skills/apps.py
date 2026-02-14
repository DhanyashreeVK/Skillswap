from django.apps import AppConfig

class SkillsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'skills'

    # Optional: ready() is used to register signals
    def ready(self):
        import skills.signals  # if you have signals like auto-create Profile

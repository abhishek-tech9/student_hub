from django.apps import AppConfig

class StudentPlatformConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'student_platform'

    def ready(self):
        import student_platform.signals

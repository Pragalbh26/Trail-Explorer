import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'trail_engine.settings')
app = Celery('trail_engine')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
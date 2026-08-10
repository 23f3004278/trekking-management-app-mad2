from celery import Celery
from celery.schedules import crontab
from config import Config


celery = Celery(
    "mad2",
    broker=Config.CELERY_BROKER_URL,
    backend=Config.CELERY_RESULT_BACKEND,
    include=["workers.tasks"]
)

celery.conf.update(
    timezone="Asia/Kolkata",
    enable_utc=False,
    beat_schedule={
        "daily-trek-reminder": {
            "task": "workers.tasks.send_upcoming_trek_reminders",
            "schedule": crontab(hour=8, minute=0),
        },
        "monthly-trekking-report": {
            "task": "workers.tasks.generate_monthly_report",
            "schedule": 2592000.0,
        }
    }
)
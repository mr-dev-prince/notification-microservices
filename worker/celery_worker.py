import app.tasks
from celery import Celery
import os

celery = Celery(
    "notification_worker",
    broker=os.getenv("RABBITMQ_URL"),
    backend=os.getenv("REDIS_URL"),
)

import app.tasks.notification_tasks
celery.conf.task_routes = {
    "app.tasks.notification_tasks.send_email_task": {"queue": "notifications"}
}

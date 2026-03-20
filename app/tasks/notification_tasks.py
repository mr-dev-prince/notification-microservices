from worker.celery_worker import celery
from app.services.email_service import send_email


@celery.task(bind=True, max_retries=3)
def process_event(self, event: dict):
    try:
        event_type = event.get("event")
        data = event.get("data")

        print("Processing event:", event_type)

        if event_type == "EXPENSE_ADDED":
            send_email(
                to_email=data["user_email"],
                subject="Expense Added",
                body=f"You added ₹{data['amount']} in group {data['group_id']}",
            )

    except Exception as e:
        raise self.retry(exc=e, countdown=5)

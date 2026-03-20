import pika
import json
import os
import time
from app.tasks.notification_tasks import process_event

def connect_with_retry():
    while True:
        try:
            connection = pika.BlockingConnection(
                pika.URLParameters(os.getenv("RABBITMQ_URL"))
            )
            print("Connected to RabbitMQ")
            return connection
        except Exception as e:
            print("RabbitMQ not ready, retrying...", e)
            time.sleep(5)


def start_consumer():
    connection = connect_with_retry()
    channel = connection.channel()

    channel.queue_declare(queue="notifications", durable=True)

    def callback(ch, method, properties, body):
        print("🔥 CALLBACK TRIGGERED")
        event = json.loads(body)
        print("📩 Event received:", event)

        process_event.delay(event)

    channel.basic_consume(
        queue="notifications", on_message_callback=callback, auto_ack=True
    )

    print("Waiting for events...")
    channel.start_consuming()


if __name__ == "__main__":
    start_consumer()


import os
import requests

WEBHOOK_URL = "http://localhost:8000/webhook/orders"
WEBHOOK_SECRET = os.environ["WEBHOOK_SECRET"]


def send_webhook(order):
    response = requests.post(
        WEBHOOK_URL,
        json=order,
        headers={
            "X-Webhook-Secret": WEBHOOK_SECRET
        },
        timeout=10
    )

    print(response.status_code)
    print(response.json())


def create_order(order_id, customer, total):
    order = {
        "order_id": order_id,
        "customer": customer,
        "total": total
    }

    send_webhook(order)


# Test valid orders
create_order(101, "Tony", 25.50)
create_order(102, "Steve", 49.99)
create_order(103, "Natasha", 15.00)

# Test duplicate orders
create_order(101, "Tony", 25.50)

# Test invalid data
create_order("banana", "Loki", 29.99)


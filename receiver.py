
import os
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from secrets import compare_digest

app = FastAPI()

WEBHOOK_SECRET = os.environ["WEBHOOK_SECRET"]

processed_orders = set()


class Order(BaseModel):
    order_id: int
    customer: str
    total: float


@app.post("/webhook/orders")
def receive_order(
    order: Order,
    x_webhook_secret: str = Header(default="")
):
    # Verify the webhook secret
    if not compare_digest(x_webhook_secret, WEBHOOK_SECRET):
        raise HTTPException(
            status_code=401,
            detail="Invalid webhook secret"
        )

    # Check for duplicate orders
    if order.order_id in processed_orders:
        return {
            "status": "duplicate",
            "order_id": order.order_id
        }

    # Process the new order
    processed_orders.add(order.order_id)

    print(f"New order received: {order.customer}")

    return {
        "status": "received",
        "order_id": order.order_id
    }

import uuid
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.domain import Order
from app.store import events, orders
from app.worker import process_order

app = FastAPI(title="Event-Driven Orders Service")


class CreateOrderRequest(BaseModel):
    item: str = Field(min_length=2, max_length=100)
    quantity: int = Field(ge=1, le=1000)


@app.get("/")
def root() -> dict[str, str]:
    return {"service": "event-driven-orders-service", "status": "ok"}


@app.post("/orders")
async def create_order(payload: CreateOrderRequest) -> dict[str, str]:
    order_id = str(uuid.uuid4())
    orders[order_id] = Order(
        id=order_id,
        item=payload.item,
        quantity=payload.quantity,
        status="pending",
    )
    events.append({"type": "order.created", "order_id": order_id})
    await process_order(order_id)
    return {"order_id": order_id}


@app.get("/orders/{order_id}")
def get_order(order_id: str) -> dict[str, str | int]:
    order = orders.get(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="order not found")
    return {
        "id": order.id,
        "item": order.item,
        "quantity": order.quantity,
        "status": order.status,
    }


@app.get("/events")
def list_events() -> list[dict[str, str]]:
    return events

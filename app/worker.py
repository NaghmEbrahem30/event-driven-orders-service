import asyncio

from app.store import events, orders


async def process_order(order_id: str) -> None:
    order = orders.get(order_id)
    if not order:
        return
    order.status = "processing"
    events.append({"type": "order.processing", "order_id": order_id})
    await asyncio.sleep(0.05)
    order.status = "completed"
    events.append({"type": "order.completed", "order_id": order_id})

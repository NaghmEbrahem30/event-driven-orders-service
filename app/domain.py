from dataclasses import dataclass
from typing import Literal

OrderStatus = Literal["pending", "processing", "completed"]


@dataclass
class Order:
    id: str
    item: str
    quantity: int
    status: OrderStatus

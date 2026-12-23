from dataclasses import dataclass


@dataclass
class Order:
    id: str
    paid_cents: int
    refunded_cents: int = 0
    status: str = "PAID"


def refund(order: Order) -> None:
    """Give all the money of an order back."""
    order.refunded_cents = order.paid_cents
    order.status = "REFUNDED"

from dataclasses import dataclass

from shop.errors import ShopError


@dataclass
class Order:
    id: str
    paid_cents: int
    refunded_cents: int = 0
    status: str = "PAID"


def refund(order: Order, amount_cents: int | None = None) -> None:
    """Give money of an order back: the amount, or everything that is left."""
    left = order.paid_cents - order.refunded_cents
    amount = left if amount_cents is None else amount_cents
    if amount <= 0:
        raise ShopError("INVALID_AMOUNT", "A refund must be more than zero")
    if amount > left:
        raise ShopError("REFUND_TOO_LARGE", f"Only {left} cents are left to refund")
    order.refunded_cents += amount
    order.status = "REFUNDED" if order.refunded_cents == order.paid_cents else "PARTIALLY_REFUNDED"

from dataclasses import dataclass

from shop.errors import ShopError
from shop.money import percent_of


@dataclass(frozen=True)
class Coupon:
    code: str
    percent: int


COUPONS = {
    "WELCOME10": Coupon("WELCOME10", 10),
    "SUMMER15": Coupon("SUMMER15", 15),
}


def find_coupon(code: str) -> Coupon:
    coupon = COUPONS.get(code.upper())
    if coupon is None:
        raise ShopError("UNKNOWN_COUPON", f"There is no coupon {code}")
    return coupon


def apply_coupon(amount_cents: int, coupon: Coupon) -> int:
    """The amount after the discount of the coupon."""
    return amount_cents - percent_of(amount_cents, coupon.percent)

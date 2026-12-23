from dataclasses import dataclass
from datetime import date

from shop.errors import ShopError
from shop.money import percent_of


@dataclass(frozen=True)
class Coupon:
    code: str
    percent: int
    expires_on: date | None = None


COUPONS = {
    "WELCOME10": Coupon("WELCOME10", 10),
    "SUMMER15": Coupon("SUMMER15", 15),
}


def find_coupon(code: str, today: date | None = None) -> Coupon:
    coupon = COUPONS.get(code.upper())
    if coupon is None:
        raise ShopError("UNKNOWN_COUPON", f"There is no coupon {code}")
    if today is not None and coupon.expires_on is not None and today > coupon.expires_on:
        raise ShopError("COUPON_EXPIRED", f"The coupon {coupon.code} ended on {coupon.expires_on}")
    return coupon


def apply_coupon(amount_cents: int, coupon: Coupon) -> int:
    """The amount after the discount of the coupon."""
    return amount_cents - percent_of(amount_cents, coupon.percent)

from shop.coupons import Coupon, apply_coupon

SHIPPING_CENTS = 495
FREE_SHIPPING_FROM_CENTS = 5000


def subtotal(lines: list[tuple[int, int]]) -> int:
    """The sum of the lines. Each line is a unit price in cents and a quantity."""
    return sum(price * quantity for price, quantity in lines)


def order_total(lines: list[tuple[int, int]], coupon: Coupon | None = None) -> int:
    """What the customer pays: products, less the coupon, plus shipping."""
    products = subtotal(lines)
    if coupon is not None:
        products = apply_coupon(products, coupon)
    shipping = 0 if products >= FREE_SHIPPING_FROM_CENTS else SHIPPING_CENTS
    return products + shipping

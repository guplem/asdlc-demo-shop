from shop.checkout import order_total, subtotal
from shop.coupons import find_coupon


def test_subtotal_adds_every_line():
    assert subtotal([(1000, 2), (250, 1)]) == 2250


def test_small_order_pays_shipping():
    assert order_total([(1000, 1)]) == 1495


def test_large_order_ships_for_free():
    assert order_total([(5000, 1)]) == 5000


def test_coupon_can_take_free_shipping_away():
    assert order_total([(5200, 1)], find_coupon("WELCOME10")) == 4680 + 495


def test_order_still_large_after_the_coupon_ships_for_free():
    assert order_total([(6000, 1)], find_coupon("WELCOME10")) == 5400

import pytest

from shop.errors import ShopError
from shop.orders import Order, refund


def test_refund_gives_all_the_money_back():
    order = Order("A1", paid_cents=3000)
    refund(order)
    assert order.refunded_cents == 3000
    assert order.status == "REFUNDED"


def test_part_of_an_order_can_be_refunded():
    order = Order("A1", paid_cents=3000)
    refund(order, 1000)
    assert order.refunded_cents == 1000
    assert order.status == "PARTIALLY_REFUNDED"


def test_several_refunds_add_up():
    order = Order("A1", paid_cents=3000)
    refund(order, 1000)
    refund(order, 2000)
    assert order.refunded_cents == 3000
    assert order.status == "REFUNDED"


def test_refund_without_an_amount_gives_back_what_is_left():
    order = Order("A1", paid_cents=3000)
    refund(order, 1000)
    refund(order)
    assert order.refunded_cents == 3000
    assert order.status == "REFUNDED"


@pytest.mark.parametrize(("amount", "code"), [(2500, "REFUND_TOO_LARGE"), (0, "INVALID_AMOUNT"), (-100, "INVALID_AMOUNT")])
def test_wrong_amount_is_refused_and_changes_nothing(amount, code):
    order = Order("A1", paid_cents=3000)
    refund(order, 1000)
    with pytest.raises(ShopError) as error:
        refund(order, amount)
    assert error.value.code == code
    assert order.refunded_cents == 1000
    assert order.status == "PARTIALLY_REFUNDED"

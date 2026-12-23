from shop.orders import Order, refund


def test_refund_gives_all_the_money_back():
    order = Order("A1", paid_cents=3000)
    refund(order)
    assert order.refunded_cents == 3000
    assert order.status == "REFUNDED"

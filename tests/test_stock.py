from shop.stock import Stock


def test_reserve_takes_units_out_of_the_stock():
    stock = Stock({"mug": 5, "cap": 2})
    stock.reserve([("mug", 3), ("cap", 1)])
    assert stock.available("mug") == 2
    assert stock.available("cap") == 1


def test_unknown_product_has_no_units():
    assert Stock({}).available("mug") == 0

import pytest

from shop.errors import ShopError
from shop.stock import Stock


def test_reserve_takes_units_out_of_the_stock():
    stock = Stock({"mug": 5, "cap": 2})
    stock.reserve([("mug", 3), ("cap", 1)])
    assert stock.available("mug") == 2
    assert stock.available("cap") == 1


def test_unknown_product_has_no_units():
    assert Stock({}).available("mug") == 0


def test_too_many_units_are_refused():
    stock = Stock({"mug": 2})
    with pytest.raises(ShopError) as error:
        stock.reserve([("mug", 3)])
    assert error.value.code == "OUT_OF_STOCK"


def test_refused_order_changes_nothing():
    stock = Stock({"mug": 5, "cap": 1})
    with pytest.raises(ShopError):
        stock.reserve([("mug", 2), ("cap", 2)])
    assert stock.available("mug") == 5
    assert stock.available("cap") == 1


def test_lines_of_the_same_product_count_together():
    stock = Stock({"mug": 3})
    with pytest.raises(ShopError):
        stock.reserve([("mug", 2), ("mug", 2)])
    assert stock.available("mug") == 3


def test_last_units_can_be_reserved():
    stock = Stock({"mug": 2})
    stock.reserve([("mug", 2)])
    assert stock.available("mug") == 0

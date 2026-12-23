import pytest

from shop.coupons import apply_coupon, find_coupon
from shop.errors import ShopError


def test_coupon_takes_its_percent_off():
    assert apply_coupon(2000, find_coupon("WELCOME10")) == 1800


def test_coupon_code_ignores_case():
    assert find_coupon("welcome10").code == "WELCOME10"


def test_unknown_coupon_is_refused():
    with pytest.raises(ShopError) as error:
        find_coupon("NOPE")
    assert error.value.code == "UNKNOWN_COUPON"

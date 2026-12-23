from datetime import date

import pytest

from shop.coupons import COUPONS, Coupon, apply_coupon, find_coupon
from shop.errors import ShopError


def test_coupon_takes_its_percent_off():
    assert apply_coupon(2000, find_coupon("WELCOME10")) == 1800


def test_coupon_code_ignores_case():
    assert find_coupon("welcome10").code == "WELCOME10"


def test_unknown_coupon_is_refused():
    with pytest.raises(ShopError) as error:
        find_coupon("NOPE")
    assert error.value.code == "UNKNOWN_COUPON"


def test_discount_is_rounded_half_up():
    assert apply_coupon(999, find_coupon("SUMMER15")) == 849


def test_half_a_cent_of_discount_rounds_up():
    assert apply_coupon(5, find_coupon("WELCOME10")) == 4


@pytest.fixture
def spring_coupon(monkeypatch):
    monkeypatch.setitem(COUPONS, "SPRING", Coupon("SPRING", 20, expires_on=date(2026, 5, 31)))


def test_coupon_is_refused_after_its_last_day(spring_coupon):
    with pytest.raises(ShopError) as error:
        find_coupon("SPRING", date(2026, 6, 1))
    assert error.value.code == "COUPON_EXPIRED"


def test_coupon_works_on_its_last_day(spring_coupon):
    assert find_coupon("SPRING", date(2026, 5, 31)).percent == 20


def test_coupon_with_no_date_never_expires(spring_coupon):
    assert find_coupon("WELCOME10", date(2099, 1, 1)).percent == 10


def test_coupon_is_not_checked_without_a_date(spring_coupon):
    assert find_coupon("SPRING").percent == 20

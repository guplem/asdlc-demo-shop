# Code conventions

- Money is always an `int` in cents. Never return a `float`.
- Round money half up, with `shop.money.percent_of`. Never use `int()` or `round()` on money.
- A business error is a `ShopError` with an upper case code, such as `ShopError("UNKNOWN_COUPON", "...")`.
- An operation that fails changes nothing: check everything first, then write.
- Never read the clock inside the logic. The caller passes the date.

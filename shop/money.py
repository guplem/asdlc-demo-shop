def percent_of(amount_cents: int, percent: int) -> int:
    """`percent` % of an amount, rounded half up to whole cents."""
    return (amount_cents * percent + 50) // 100

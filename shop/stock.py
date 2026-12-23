class Stock:
    """The units of each product that can still be sold."""

    def __init__(self, units: dict[str, int]) -> None:
        self._units = dict(units)

    def available(self, sku: str) -> int:
        return self._units.get(sku, 0)

    def reserve(self, lines: list[tuple[str, int]]) -> None:
        """Take the units of an order out of the stock. Each line is a product and a quantity."""
        for sku, quantity in lines:
            self._units[sku] = self.available(sku) - quantity

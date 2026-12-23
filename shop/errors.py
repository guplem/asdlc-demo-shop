class ShopError(Exception):
    """A business error. `code` is stable, so callers can compare it."""

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code

def script(*outcomes):
    """Fake server: each call returns (or raises) the next outcome."""
    items = list(outcomes)

    def call():
        x = items.pop(0)
        if isinstance(x, Exception):
            raise x
        return x

    return call

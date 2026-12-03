def price_with_tax(price, discount=0, rate=0.09):
    """Return the price after applying a 9% tax."""
    return (price - discount) * (1 + rate)

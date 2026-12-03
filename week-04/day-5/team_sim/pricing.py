def price_with_tax(price, discount=0, rate=0.09):
    return (price - discount) * (1 + rate)

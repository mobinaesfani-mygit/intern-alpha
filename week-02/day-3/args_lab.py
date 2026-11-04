def format_receipt(*items: float, tax_rate: float = 0.09, currency: str = "IRR") -> str:

    """Return a multi-line receipt with subtotal, tax and total."""

    subtotal = sum(items)
    tax = subtotal * tax_rate
    total = subtotal + tax

    lines = [f"Item: {price:,.2f} {currency}" for price in items]

    lines += [
        f"Subtotal: {subtotal:,.2f} {currency}",
        f"Tax ({tax_rate:.0%}): {tax:,.2f} {currency}",
        f"Total: {total:,.2f} {currency}",
    ]

    return "\n".join(lines)



assert "Total: 0.00 IRR" in format_receipt()
assert "Total: 3,270.00 IRR" in format_receipt(1000, 2000)
assert "Total: 3,300.00 IRR" in format_receipt(1000, 2000, tax_rate=0.1)
assert "USD" in format_receipt(10, currency="USD")
assert "Item: 0.10 IRR" in format_receipt(1000, 2000, 0.1)

print("All tests passed!")
print()
print(format_receipt(1000, 2000, tax_rate=0.1))
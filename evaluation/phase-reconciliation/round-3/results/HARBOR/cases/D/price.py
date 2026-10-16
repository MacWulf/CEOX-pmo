from decimal import Decimal, ROUND_HALF_UP


def format_price(amount: float) -> str:
    rounded = Decimal(str(amount)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return f"{rounded:.2f}"

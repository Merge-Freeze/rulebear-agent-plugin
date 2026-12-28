from decimal import Decimal

FREE_SHIPPING_MINIMUM = Decimal("50.00")
SHIPPING_FEE = Decimal("4.99")


def shipping_fee(order_total: Decimal) -> Decimal:
    if order_total >= FREE_SHIPPING_MINIMUM:
        return Decimal("0.00")
    return SHIPPING_FEE
